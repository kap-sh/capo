"""Generated from Smithy shape ``com.amazonaws.directoryservice#Trust``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.created_date_time
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.last_updated_date_time
    import capo_directory_service.types.remote_domain_name
    import capo_directory_service.types.selective_auth
    import capo_directory_service.types.state_last_updated_date_time
    import capo_directory_service.types.trust_direction
    import capo_directory_service.types.trust_id
    import capo_directory_service.types.trust_state
    import capo_directory_service.types.trust_state_reason
    import capo_directory_service.types.trust_type


class Trust(TypedDict, closed=True):
    directory_id: NotRequired["capo_directory_service.types.directory_id.DirectoryId"]
    """<p>The Directory ID of the Amazon Web Services directory involved in the trust relationship.</p>"""
    trust_id: NotRequired["capo_directory_service.types.trust_id.TrustId"]
    """<p>The unique ID of the trust relationship.</p>"""
    remote_domain_name: NotRequired[
        "capo_directory_service.types.remote_domain_name.RemoteDomainName"
    ]
    """<p>The Fully Qualified Domain Name (FQDN) of the external domain involved in the trust relationship.</p>"""
    trust_type: NotRequired["capo_directory_service.types.trust_type.TrustType"]
    """<p>The trust relationship type. <code>Forest</code> is the default.</p>"""
    trust_direction: NotRequired[
        "capo_directory_service.types.trust_direction.TrustDirection"
    ]
    """<p>The trust relationship direction.</p>"""
    trust_state: NotRequired["capo_directory_service.types.trust_state.TrustState"]
    """<p>The trust relationship state.</p>"""
    created_date_time: NotRequired[
        "capo_directory_service.types.created_date_time.CreatedDateTime"
    ]
    """<p>The date and time that the trust relationship was created.</p>"""
    last_updated_date_time: NotRequired[
        "capo_directory_service.types.last_updated_date_time.LastUpdatedDateTime"
    ]
    """<p>The date and time that the trust relationship was last updated.</p>"""
    state_last_updated_date_time: NotRequired[
        "capo_directory_service.types.state_last_updated_date_time.StateLastUpdatedDateTime"
    ]
    """<p>The date and time that the TrustState was last updated.</p>"""
    trust_state_reason: NotRequired[
        "capo_directory_service.types.trust_state_reason.TrustStateReason"
    ]
    """<p>The reason for the TrustState.</p>"""
    selective_auth: NotRequired[
        "capo_directory_service.types.selective_auth.SelectiveAuth"
    ]
    """<p>Current state of selective authentication for the trust.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Trust:
    out: Trust = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("TrustId") is not None:
        out["trust_id"] = data["TrustId"]
    if data.get("RemoteDomainName") is not None:
        out["remote_domain_name"] = data["RemoteDomainName"]
    if data.get("TrustType") is not None:
        import capo_directory_service.types.trust_type

        out["trust_type"] = (
            capo_directory_service.types.trust_type._deserialize_aws_json_1_1(
                data["TrustType"]
            )
        )
    if data.get("TrustDirection") is not None:
        import capo_directory_service.types.trust_direction

        out["trust_direction"] = (
            capo_directory_service.types.trust_direction._deserialize_aws_json_1_1(
                data["TrustDirection"]
            )
        )
    if data.get("TrustState") is not None:
        import capo_directory_service.types.trust_state

        out["trust_state"] = (
            capo_directory_service.types.trust_state._deserialize_aws_json_1_1(
                data["TrustState"]
            )
        )
    if data.get("CreatedDateTime") is not None:
        import capo_directory_service.types.created_date_time

        out["created_date_time"] = (
            capo_directory_service.types.created_date_time._deserialize_aws_json_1_1(
                data["CreatedDateTime"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_aws_json_1_1(
                data["LastUpdatedDateTime"]
            )
        )
    if data.get("StateLastUpdatedDateTime") is not None:
        import capo_directory_service.types.state_last_updated_date_time

        out["state_last_updated_date_time"] = (
            capo_directory_service.types.state_last_updated_date_time._deserialize_aws_json_1_1(
                data["StateLastUpdatedDateTime"]
            )
        )
    if data.get("TrustStateReason") is not None:
        out["trust_state_reason"] = data["TrustStateReason"]
    if data.get("SelectiveAuth") is not None:
        import capo_directory_service.types.selective_auth

        out["selective_auth"] = (
            capo_directory_service.types.selective_auth._deserialize_aws_json_1_1(
                data["SelectiveAuth"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Trust:
    out: Trust = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("TrustId") is not None:
        out["trust_id"] = data["TrustId"]
    if data.get("RemoteDomainName") is not None:
        out["remote_domain_name"] = data["RemoteDomainName"]
    if data.get("TrustType") is not None:
        import capo_directory_service.types.trust_type

        out["trust_type"] = capo_directory_service.types.trust_type._deserialize_cbor(
            data["TrustType"]
        )
    if data.get("TrustDirection") is not None:
        import capo_directory_service.types.trust_direction

        out["trust_direction"] = (
            capo_directory_service.types.trust_direction._deserialize_cbor(
                data["TrustDirection"]
            )
        )
    if data.get("TrustState") is not None:
        import capo_directory_service.types.trust_state

        out["trust_state"] = capo_directory_service.types.trust_state._deserialize_cbor(
            data["TrustState"]
        )
    if data.get("CreatedDateTime") is not None:
        import capo_directory_service.types.created_date_time

        out["created_date_time"] = (
            capo_directory_service.types.created_date_time._deserialize_cbor(
                data["CreatedDateTime"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_cbor(
                data["LastUpdatedDateTime"]
            )
        )
    if data.get("StateLastUpdatedDateTime") is not None:
        import capo_directory_service.types.state_last_updated_date_time

        out["state_last_updated_date_time"] = (
            capo_directory_service.types.state_last_updated_date_time._deserialize_cbor(
                data["StateLastUpdatedDateTime"]
            )
        )
    if data.get("TrustStateReason") is not None:
        out["trust_state_reason"] = data["TrustStateReason"]
    if data.get("SelectiveAuth") is not None:
        import capo_directory_service.types.selective_auth

        out["selective_auth"] = (
            capo_directory_service.types.selective_auth._deserialize_cbor(
                data["SelectiveAuth"]
            )
        )
    return out
