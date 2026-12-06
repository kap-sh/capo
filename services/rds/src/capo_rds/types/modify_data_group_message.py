"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDataGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.boolean_optional
    import capo_rds.types.data_group_endpoint_name
    import capo_rds.types.data_group_identifier


class ModifyDataGroupMessage(TypedDict, closed=True):
    data_group_identifier: NotRequired[
        "capo_rds.types.data_group_identifier.DataGroupIdentifier"
    ]
    """<p>The data group to modify. You can specify:</p> <ul> <li> <p>The data group identifier.</p> </li> <li> <p>The data group ARN.</p> </li> </ul>"""
    enable_endpoint: NotRequired["capo_rds.types.boolean_optional.BooleanOptional"]
    """<p>Specifies whether to enable the data group endpoint. To enable the endpoint, specify <code>true</code> and <code>DataGroupEndpointName</code>. To disable it, specify <code>false</code>.</p>"""
    data_group_endpoint_name: NotRequired[
        "capo_rds.types.data_group_endpoint_name.DataGroupEndpointName"
    ]
    """<p>The name of the data group endpoint. The name must be unique in your Amazon Web Services account in the current Amazon Web Services Region.</p> <p>To rename an existing endpoint, specify the new name without <code>EnableEndpoint</code>.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: ModifyDataGroupMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_group_identifier" in value:
        pairs.append(
            (f"{key_prefix}DataGroupIdentifier", str(value["data_group_identifier"]))
        )
    if "enable_endpoint" in value:
        pairs.append(
            (
                f"{key_prefix}EnableEndpoint",
                "true" if value["enable_endpoint"] else "false",
            )
        )
    if "data_group_endpoint_name" in value:
        pairs.append(
            (
                f"{key_prefix}DataGroupEndpointName",
                str(value["data_group_endpoint_name"]),
            )
        )


def deserialize_query(el: Element) -> ModifyDataGroupMessage:
    out: ModifyDataGroupMessage = {}  # type: ignore[typeddict-item]
    child_data_group_identifier = el.find("DataGroupIdentifier")
    if child_data_group_identifier is not None:
        out["data_group_identifier"] = str(child_data_group_identifier.text or "")
    child_enable_endpoint = el.find("EnableEndpoint")
    if child_enable_endpoint is not None:
        out["enable_endpoint"] = (child_enable_endpoint.text or "").lower() == "true"
    child_data_group_endpoint_name = el.find("DataGroupEndpointName")
    if child_data_group_endpoint_name is not None:
        out["data_group_endpoint_name"] = str(child_data_group_endpoint_name.text or "")
    return out
