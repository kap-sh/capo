"""Generated from Smithy shape ``com.amazonaws.ec2#ReleaseHostsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.request_host_id_list


class ReleaseHostsRequest(TypedDict, closed=True):
    host_ids: NotRequired["capo_ec2.types.request_host_id_list.RequestHostIdList"]
    """<p>The IDs of the Dedicated Hosts to release.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReleaseHostsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "host_ids" in value:
        import capo_ec2.types.request_host_id_list

        capo_ec2.types.request_host_id_list._serialize_ec2_query(
            value["host_ids"], pairs, f"{key_prefix}HostId"
        )
