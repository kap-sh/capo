"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DefineIndexFieldRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name
    import capo_cloudsearch.types.index_field


class DefineIndexFieldRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"
    index_field: "capo_cloudsearch.types.index_field.IndexField"
    """<p>The index field and field options you want to configure. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DefineIndexFieldRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))
    import capo_cloudsearch.types.index_field

    capo_cloudsearch.types.index_field._serialize_query(
        value["index_field"], pairs, f"{key_prefix}IndexField"
    )
