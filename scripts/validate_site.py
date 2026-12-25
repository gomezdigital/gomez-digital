#!/usr/bin/env python3
"""Dependency-free checks for Gomez Digital's static website."""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class PageAudit(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.duplicates: set[str] = set()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._record(attrs)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._record(attrs)

    def _record(self, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.duplicates.add(element_id)
            self.ids.add(element_id)

        for name in ("href", "src"):
            value = values.get(name)
            if value:
                self.references.append(value.strip())


def parse_page(path: Path) -> PageAudit:
    audit = PageAudit()
    try:
        audit.feed(path.read_text(encoding="utf-8"))
        audit.close()
    except (OSError, UnicodeError) as exc:
        raise RuntimeError(f"Could not read {path.relative_to(ROOT)}: {exc}") from exc
    return audit


def resolve_local_target(page: Path, reference: str) -> tuple[Path, str]:
    parsed = urlsplit(reference)
    relative_path = unquote(parsed.path)
    if relative_path.startswith("/"):
        target = ROOT / relative_path.lstrip("/")
    elif relative_path:
        target = page.parent / relative_path
    else:
        target = page

    target = target.resolve()
    if target.is_dir():
        target = target / "index.html"
    return target, unquote(parsed.fragment)


def main() -> int:
    pages = sorted(path for path in ROOT.glob("*.html") if path.is_file())
    if not pages:
        print("ERROR: No root-level HTML pages found.")
        return 1

    audits = {page.resolve(): parse_page(page) for page in pages}
    errors: list[str] = []

    for page in pages:
        resolved_page = page.resolve()
        audit = audits[resolved_page]
        label = page.relative_to(ROOT).as_posix()

        for duplicate in sorted(audit.duplicates):
            errors.append(f"{label}: duplicate id '{duplicate}'")

        for reference in audit.references:
            parsed = urlsplit(reference)
            if parsed.scheme or parsed.netloc:
                continue

            target, fragment = resolve_local_target(page, reference)
            try:
                target.relative_to(ROOT)
            except ValueError:
                errors.append(f"{label}: local reference escapes repository: '{reference}'")
                continue

            if not target.exists() or not target.is_file():
                errors.append(f"{label}: missing local target '{reference}'")
                continue

            if fragment and target.suffix.lower() == ".html":
                target_audit = audits.get(target)
                if target_audit is None:
                    target_audit = parse_page(target)
                    audits[target] = target_audit
                if fragment not in target_audit.ids:
                    errors.append(
                        f"{label}: fragment '#{fragment}' not found in "
                        f"'{target.relative_to(ROOT).as_posix()}'"
                    )

    if errors:
        print("Website validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(f"Website validation passed for {len(pages)} HTML pages.")
    print("No duplicate IDs or broken local href/src references were found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
