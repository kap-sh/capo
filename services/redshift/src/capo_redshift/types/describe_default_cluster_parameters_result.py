"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeDefaultClusterParametersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.default_cluster_parameters


class DescribeDefaultClusterParametersResult(TypedDict, closed=True):
    default_cluster_parameters: NotRequired[
        "capo_redshift.types.default_cluster_parameters.DefaultClusterParameters"
    ]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeDefaultClusterParametersResult:
    out: DescribeDefaultClusterParametersResult = {}  # type: ignore[typeddict-item]
    child_default_cluster_parameters = el.find("DefaultClusterParameters")
    if child_default_cluster_parameters is not None:
        import capo_redshift.types.default_cluster_parameters

        out["default_cluster_parameters"] = (
            capo_redshift.types.default_cluster_parameters._deserialize_query(
                child_default_cluster_parameters
            )
        )
    return out
