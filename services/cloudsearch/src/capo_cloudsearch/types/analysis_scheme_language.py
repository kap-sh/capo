"""Generated from Smithy shape ``com.amazonaws.cloudsearch#AnalysisSchemeLanguage``."""

from typing import Literal, TypeAlias, cast

from capo_cloudsearch._protocol.xml import Element

"""<p>An <a href="http://tools.ietf.org/html/rfc4646" target="_blank">IETF RFC 4646</a> language code or <code>mul</code> for multiple languages.</p>"""
AnalysisSchemeLanguage: TypeAlias = Literal[
    "ar",
    "bg",
    "ca",
    "cs",
    "da",
    "de",
    "el",
    "en",
    "es",
    "eu",
    "fa",
    "fi",
    "fr",
    "ga",
    "gl",
    "he",
    "hi",
    "hu",
    "hy",
    "id",
    "it",
    "ja",
    "ko",
    "lv",
    "mul",
    "nl",
    "no",
    "pt",
    "ro",
    "ru",
    "sv",
    "th",
    "tr",
    "zh-Hans",
    "zh-Hant",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AnalysisSchemeLanguage) -> str:
    return value


def _from_query_text(text: str) -> AnalysisSchemeLanguage:
    return cast(AnalysisSchemeLanguage, text)


def _serialize_query(
    value: AnalysisSchemeLanguage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AnalysisSchemeLanguage:
    return _from_query_text(el.text or "")
