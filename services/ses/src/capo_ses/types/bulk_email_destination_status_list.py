"""Generated from Smithy shape ``com.amazonaws.ses#BulkEmailDestinationStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.bulk_email_destination_status

BulkEmailDestinationStatusList: TypeAlias = list[
    "capo_ses.types.bulk_email_destination_status.BulkEmailDestinationStatus"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BulkEmailDestinationStatusList:
    import capo_ses.types.bulk_email_destination_status

    out: BulkEmailDestinationStatusList = []
    for child in el.findall("member"):
        out.append(
            capo_ses.types.bulk_email_destination_status._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> BulkEmailDestinationStatusList:
    import capo_ses.types.bulk_email_destination_status

    out: BulkEmailDestinationStatusList = []
    for child in parent.findall(tag):
        out.append(
            capo_ses.types.bulk_email_destination_status._deserialize_query(child)
        )
    return out
