"""Generated from Smithy shape ``com.amazonaws.ses#SendBulkTemplatedEmailResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.bulk_email_destination_status_list


class SendBulkTemplatedEmailResponse(TypedDict, closed=True):
    status: "capo_ses.types.bulk_email_destination_status_list.BulkEmailDestinationStatusList"
    """<p>One object per intended recipient. Check each response object and retry any messages with a failure status. (Note that order of responses will be respective to order of destinations in the request.)Receipt rules enable you to specify which actions </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SendBulkTemplatedEmailResponse:
    out: SendBulkTemplatedEmailResponse = {}  # type: ignore[typeddict-item]
    child_status = el.find("Status")
    if child_status is not None:
        import capo_ses.types.bulk_email_destination_status_list

        out["status"] = (
            capo_ses.types.bulk_email_destination_status_list._deserialize_query(
                child_status
            )
        )
    else:
        out["status"] = []
    return out
