"""Generated from Smithy shape ``com.amazonaws.dsql#MultiRegionProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_arn_list
    import capo_dsql.types.region


class MultiRegionProperties(TypedDict, closed=True):
    witness_region: NotRequired["capo_dsql.types.region.Region"]
    """<p>The Amazon Web Services Region that serves as the witness region for a multi-Region cluster. The witness Region helps maintain cluster consistency and quorum.</p> <p>This property applies only to a multi-Region cluster that has two peer Regions and a witness Region. A multi-Region cluster that has three peer Regions has no witness Region and doesn't include this property.</p>"""
    clusters: NotRequired["capo_dsql.types.cluster_arn_list.ClusterArnList"]
    """<p>The Amazon Resource Names (ARNs) of the clusters in the multi-Region cluster, one cluster per Amazon Web Services Region. In a request, specify the ARNs of the peer clusters. <i>GetCluster</i> returns the ARNs of all the clusters in the multi-Region cluster, including the cluster that you requested.</p>"""
    multi_region_enabled: NotRequired["bool"]
    """<p>Specifies whether to create the cluster as part of a multi-Region cluster. To create a multi-Region cluster that has three peer Regions and no witness Region, set this property to <code>true</code> and omit <code>witnessRegion</code>. The cluster stays in the <code>PENDING_SETUP</code> state until you peer it with the other clusters by using <i>UpdateCluster</i>. For the steps, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/multi-region-aws-cli.html#creating-three-region-clusters">Create a three-Region cluster</a> in the <i>Aurora DSQL User Guide</i>.</p> <p>Specify this property only in requests. <i>GetCluster</i> doesn't return <code>multiRegionEnabled</code>.</p> <p>Aurora DSQL rejects the request in the following cases:</p> <ul> <li> <p>You provide <code>multiRegionProperties</code> without <code>multiRegionEnabled</code>, a <code>witnessRegion</code>, or <code>clusters</code>. To create a single-Region cluster, omit <code>multiRegionProperties</code>.</p> </li> <li> <p>In <i>CreateCluster</i>, you set <code>multiRegionEnabled</code> to <code>false</code> and also provide a <code>witnessRegion</code> or a non-empty <code>clusters</code> list.</p> </li> <li> <p>In <i>UpdateCluster</i>, you set <code>multiRegionEnabled</code> to <code>false</code>.</p> </li> </ul> <p>Removing <code>multiRegionProperties</code> doesn't change a multi-Region cluster into a single-Region cluster.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MultiRegionProperties) -> dict:
    out: dict = {}
    if "witness_region" in value:
        out["witnessRegion"] = value["witness_region"]
    if "clusters" in value:
        import capo_dsql.types.cluster_arn_list

        out["clusters"] = capo_dsql.types.cluster_arn_list._serialize_json(
            value["clusters"]
        )
    if "multi_region_enabled" in value:
        out["multiRegionEnabled"] = value["multi_region_enabled"]
    return out


def _deserialize_json(data: dict) -> MultiRegionProperties:
    out: MultiRegionProperties = {}  # type: ignore[typeddict-item]
    if data.get("witnessRegion") is not None:
        out["witness_region"] = data["witnessRegion"]
    if data.get("clusters") is not None:
        import capo_dsql.types.cluster_arn_list

        out["clusters"] = capo_dsql.types.cluster_arn_list._deserialize_json(
            data["clusters"]
        )
    if data.get("multiRegionEnabled") is not None:
        out["multi_region_enabled"] = data["multiRegionEnabled"]
    return out
