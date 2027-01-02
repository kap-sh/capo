"""Generated from Smithy shape ``com.amazonaws.rds#ModifyDBProxyTargetGroupResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_target_group


class ModifyDBProxyTargetGroupResponse(TypedDict, closed=True):
    db_proxy_target_group: NotRequired[
        "capo_rds.types.db_proxy_target_group.DBProxyTargetGroup"
    ]
    """<p>The settings of the modified <code>DBProxyTarget</code>.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyDBProxyTargetGroupResponse:
    out: ModifyDBProxyTargetGroupResponse = {}  # type: ignore[typeddict-item]
    child_db_proxy_target_group = el.find("DBProxyTargetGroup")
    if child_db_proxy_target_group is not None:
        import capo_rds.types.db_proxy_target_group

        out["db_proxy_target_group"] = (
            capo_rds.types.db_proxy_target_group._deserialize_query(
                child_db_proxy_target_group
            )
        )
    return out


def _redact_sensitive(value: ModifyDBProxyTargetGroupResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "db_proxy_target_group" in value:
        import capo_rds.types.db_proxy_target_group

        out["db_proxy_target_group"] = (
            capo_rds.types.db_proxy_target_group._redact_sensitive(
                value["db_proxy_target_group"]
            )
        )
    return out
