"""Generated from Smithy shape ``com.amazonaws.kafka#StartTopicReassignmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of__string_min1_max256
    import capo_kafka.types.__string
    import capo_kafka.types.__string_min1_max64
    import capo_kafka.types.__string_min1_max256


class StartTopicReassignmentRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_kafka.types.__string_min1_max64.__stringMin1Max64"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token within 24 hours, the API returns the original response without creating a duplicate operation.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    target_instance_type: NotRequired[
        "capo_kafka.types.__string_min1_max256.__stringMin1Max256"
    ]
    """<p>Instance type of the target brokers. Must exist in the cluster. Use Express instance type (e.g., express.m7g.large) for Standard-to-Express migration. Use Standard instance type (e.g., kafka.m7g.large) to move topics back to Standard.</p>"""
    topics_to_exclude: NotRequired[
        "capo_kafka.types.__list_of__string_min1_max256.__listOf__stringMin1Max256"
    ]
    """<p>Regex patterns for topics to exclude from reassignment. Evaluated after include patterns.</p>"""
    topics_to_include: NotRequired[
        "capo_kafka.types.__list_of__string_min1_max256.__listOf__stringMin1Max256"
    ]
    """<p>Regex patterns for topics to reassign. Use ['.*'] for all topics. Max 10 patterns.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartTopicReassignmentRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "target_instance_type" in value:
        out["targetInstanceType"] = value["target_instance_type"]
    if "topics_to_exclude" in value:
        import capo_kafka.types.__list_of__string_min1_max256

        out["topicsToExclude"] = (
            capo_kafka.types.__list_of__string_min1_max256._serialize_json(
                value["topics_to_exclude"]
            )
        )
    if "topics_to_include" in value:
        import capo_kafka.types.__list_of__string_min1_max256

        out["topicsToInclude"] = (
            capo_kafka.types.__list_of__string_min1_max256._serialize_json(
                value["topics_to_include"]
            )
        )
    return out
