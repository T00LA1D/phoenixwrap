from pathlib import Path

from phoenixwrap.service import wrap_file
from phoenixwrap.verify import verify_reconstruction


def test_wrap_file_json_reconstruction(tmp_path: Path) -> None:
    source = tmp_path / "sample.json"
    source.write_text('{"b":2, "a": 1}', encoding="utf-8")

    out = tmp_path / "out"
    result = wrap_file(source=source, output_dir=out)

    assert result.reconstructed.exists()
    assert result.report_path.exists()
    assert result.verification.semantic_match
    assert result.verification.accepted


def test_verify_binary_exact_match(tmp_path: Path) -> None:
    src = tmp_path / "a.bin"
    dst = tmp_path / "b.bin"
    payload = b"abc123\x00\x10"
    src.write_bytes(payload)
    dst.write_bytes(payload)

    verification = verify_reconstruction(src, dst)
    assert verification.exact_hash_match
    assert verification.accepted
