"""Read an Ascend checkout, local HF metadata and optional local vLLM Git objects.

This inventory neither imports the model nor establishes runtime support.
"""

import argparse
import json
import os
import runpy
import subprocess
from pathlib import Path

CORE_REGISTRY = "vllm/model_executor/models/registry.py"
ASCEND_REGISTRY = "vllm_ascend/models/__init__.py"
CONFIG_KEYS = (
    "architectures",
    "model_type",
    "num_hidden_layers",
    "num_attention_heads",
    "num_key_value_heads",
    "head_dim",
    "num_experts",
    "n_routed_experts",
    "max_position_embeddings",
    "sliding_window",
    "torch_dtype",
    "dtype",
    "num_nextn_predict_layers",
    "num_experts_per_tok",
    "index_topk",
)


def git(repo, *args):
    p = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
    )
    return p.stdout.rstrip("\n") if p.returncode == 0 else None


def inspect_checkpoint(directory):
    ckpt = json.loads((directory / "config.json").read_text())
    if not isinstance(ckpt, dict):
        raise ValueError("Expected a config.json object")
    summary, names = {}, set()
    for key in ("root", "text_config", "vision_config", "audio_config"):
        config = ckpt if key == "root" else ckpt.get(key)
        if not isinstance(config, dict):
            continue
        summary[key] = {k: config[k] for k in CONFIG_KEYS if k in config}
        archs = config.get("architectures", [])
        if isinstance(archs, list):
            names.update(a for a in archs if isinstance(a, str) and a)
        quant = config.get("quantization_config")
        if isinstance(quant, dict):
            summary[key]["quantization"] = {
                k: quant[k]
                for k in ("quant_method", "fmt", "weight_block_size", "activation_scheme")
                if k in quant
            }
    indices = {}
    for index in sorted(directory.glob("*.safetensors.index.json")):
        data = json.loads(index.read_text())
        mapping = data.get("weight_map") if isinstance(data, dict) else None
        if not isinstance(mapping, dict):
            indices[index.name] = {"error": "missing or malformed weight_map"}
            continue
        indices[index.name] = {
            "keys": len(mapping),
            "shard_names": len({f for f in mapping.values() if isinstance(f, str)}),
            "examples": list(mapping)[:4],
            "scale_examples": [k for k in mapping if "scale" in k][:4],
        }
    summary["indices"] = indices
    summary["local_safetensors_file_count"] = sum(1 for _ in directory.glob("*.safetensors"))
    return summary, names


def hits(source, names):
    if source is None:
        return None
    return {
        a: [
            i
            for i, line in enumerate(source.splitlines(), 1)
            if f'"{a}"' in line or f"'{a}'" in line
        ]
        for a in sorted(names)
    }


def inspect(args):
    repo = args.ascend
    report = {"ascend_head": git(repo, "rev-parse", "--verify", "HEAD")}
    names = set(args.arch)
    if args.checkpoint:
        summary, extra = inspect_checkpoint(args.checkpoint)
        report["checkpoint"] = summary
        names.update(extra)
    if not names:
        report["warning"] = "No architectures found. Supply --arch with the actual class name."
    report["ascend_worktree_literal_lines"] = hits((repo / ASCEND_REGISTRY).read_text(), names)
    report["core"] = {}
    if args.upstream:
        report["upstream_head"] = git(args.upstream, "rev-parse", "--verify", "HEAD")
    for lane in ("main-verified", "release-tag"):
        path = repo / ".github" / f"vllm-{lane}.commit"
        ref = path.read_text().strip() if path.exists() else ""
        entry = report["core"][lane] = {"ref": ref or None}
        if not ref or not args.upstream:
            entry["status"] = "no pin file or empty" if not ref else "no upstream checkout supplied"
            continue
        if ref.startswith("-") or any(not (c.isalnum() or c in "._-/") for c in ref):
            entry["status"] = "unexpected ref format"
            continue
        oid = git(args.upstream, "rev-parse", "--verify", ref + "^{commit}")
        if not oid:
            entry["status"] = "pin absent from local Git objects"
            continue
        entry["commit"] = oid
        source = git(args.upstream, "show", f"{oid}:{CORE_REGISTRY}")
        entry["status"] = "registry read" if source is not None else "registry unavailable at pin"
        entry["literal_lines"] = hits(source, names)
    report["scope"] = (
        "Exact quoted strings only. Inspect aliases, nested models, guards, imports and the first "
        "forward manually. An absent index can be a single-file checkpoint."
    )
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ascend", type=Path, default=Path.cwd(), help="vllm-ascend root")
    parser.add_argument("--upstream", type=Path, help="local vllm Git checkout")
    parser.add_argument("--checkpoint", type=Path, help="local HF checkpoint directory")
    parser.add_argument(
        "--arch", action="append", default=[], help="architecture class, repeatable"
    )
    args = parser.parse_args()
    if not args.checkpoint and not args.arch:
        parser.error("Supply --checkpoint or --arch")
    try:
        data = json.dumps(inspect(args), ensure_ascii=False, indent=2)
        privacy = runpy.run_path(str(Path(__file__).with_name("privacy.py")))
        if privacy["contains_identity"](data, privacy["protected"]()):
            parser.error("Review checkpoint metadata privately. Identifying text was detected.")
        print(data)
    except (OSError, ValueError, TypeError):
        parser.error("Verify local metadata and paths privately.")


if __name__ == "__main__":
    main()
