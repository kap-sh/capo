"""Generated from Smithy shape ``com.amazonaws.dataexchange#ScopeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of_lake_formation_tag_policies
    import capo_dataexchange.types.list_of_redshift_data_shares
    import capo_dataexchange.types.list_of_s3_data_accesses


class ScopeDetails(TypedDict, closed=True):
    lake_formation_tag_policies: NotRequired[
        "capo_dataexchange.types.list_of_lake_formation_tag_policies.ListOfLakeFormationTagPolicies"
    ]
    """<p>Underlying LF resources that will be affected by this notification.</p>"""
    redshift_data_shares: NotRequired[
        "capo_dataexchange.types.list_of_redshift_data_shares.ListOfRedshiftDataShares"
    ]
    """<p>Underlying Redshift resources that will be affected by this notification.</p>"""
    s3_data_accesses: NotRequired[
        "capo_dataexchange.types.list_of_s3_data_accesses.ListOfS3DataAccesses"
    ]
    """<p>Underlying S3 resources that will be affected by this notification.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScopeDetails) -> dict:
    out: dict = {}
    if "lake_formation_tag_policies" in value:
        import capo_dataexchange.types.list_of_lake_formation_tag_policies

        out["LakeFormationTagPolicies"] = (
            capo_dataexchange.types.list_of_lake_formation_tag_policies._serialize_json(
                value["lake_formation_tag_policies"]
            )
        )
    if "redshift_data_shares" in value:
        import capo_dataexchange.types.list_of_redshift_data_shares

        out["RedshiftDataShares"] = (
            capo_dataexchange.types.list_of_redshift_data_shares._serialize_json(
                value["redshift_data_shares"]
            )
        )
    if "s3_data_accesses" in value:
        import capo_dataexchange.types.list_of_s3_data_accesses

        out["S3DataAccesses"] = (
            capo_dataexchange.types.list_of_s3_data_accesses._serialize_json(
                value["s3_data_accesses"]
            )
        )
    return out
