"""Generated from Smithy shape ``com.amazonaws.sagemaker#SearchResultsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.search_record

SearchResultsList: TypeAlias = list["capo_sagemaker.types.search_record.SearchRecord"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SearchResultsList:
    import capo_sagemaker.types.search_record

    out: SearchResultsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.search_record._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: SearchResultsList) -> list[Any]:
    import capo_sagemaker.types.search_record

    return [
        capo_sagemaker.types.search_record._redact_sensitive(item) for item in value
    ]
