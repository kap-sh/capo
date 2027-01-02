"""Generated from Smithy shape ``com.amazonaws.grafana#VpcConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.security_group_ids
    import capo_grafana.types.subnet_ids


class VpcConfiguration(TypedDict, closed=True):
    security_group_ids: "capo_grafana.types.security_group_ids.SecurityGroupIds"
    """<p>The list of Amazon EC2 security group IDs attached to the Amazon VPC for your Grafana workspace to connect. Duplicates not allowed.</p>"""
    subnet_ids: "capo_grafana.types.subnet_ids.SubnetIds"
    """<p>The list of Amazon EC2 subnet IDs created in the Amazon VPC for your Grafana workspace to connect. Duplicates not allowed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VpcConfiguration) -> dict:
    out: dict = {}
    import capo_grafana.types.security_group_ids

    out["securityGroupIds"] = capo_grafana.types.security_group_ids._serialize_json(
        value["security_group_ids"]
    )
    import capo_grafana.types.subnet_ids

    out["subnetIds"] = capo_grafana.types.subnet_ids._serialize_json(
        value["subnet_ids"]
    )
    return out


def _deserialize_json(data: dict) -> VpcConfiguration:
    out: VpcConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("securityGroupIds") is not None:
        import capo_grafana.types.security_group_ids

        out["security_group_ids"] = (
            capo_grafana.types.security_group_ids._deserialize_json(
                data["securityGroupIds"]
            )
        )
    else:
        out["security_group_ids"] = []
    if data.get("subnetIds") is not None:
        import capo_grafana.types.subnet_ids

        out["subnet_ids"] = capo_grafana.types.subnet_ids._deserialize_json(
            data["subnetIds"]
        )
    else:
        out["subnet_ids"] = []
    return out
