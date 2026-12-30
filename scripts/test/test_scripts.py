import sys

import format_cpp


def test_source_discovery_and_length_limit(tmp_path):
    for directory in ("src", "test", "deps"):
        (tmp_path / directory).mkdir()
    long_file = tmp_path / "src" / "long.cpp"
    long_file.write_text("\n" * (format_cpp.MAX_LINES + 1))
    (tmp_path / "src" / "limit.H").write_text("\n" * format_cpp.MAX_LINES)
    (tmp_path / "test" / "notes.md").write_text("text")
    (tmp_path / "deps" / "other.cpp").write_text("text")
    sources = format_cpp.find_sources(tmp_path, ("src", "test"))
    assert {path.name for path in sources} == {"limit.H", "long.cpp"}
    assert format_cpp.find_long_files(sources) == [(long_file, format_cpp.MAX_LINES + 1)]


def test_format_uses_the_shared_style(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    source = tmp_path / "src" / "example.cpp"
    source.parent.mkdir()
    source.write_text("int* find() {\n  return nullptr;\n}\n")

    monkeypatch.setattr(sys, "argv", ["format_cpp.py", "--check", "src"])
    assert format_cpp.main() == 1
    monkeypatch.setattr(sys, "argv", ["format_cpp.py", "--format", "src"])
    assert format_cpp.main() == 0
    # The default style of clang-format would indent by two and move the star.
    assert source.read_text() == "int* find() {\n    return nullptr;\n}\n"
