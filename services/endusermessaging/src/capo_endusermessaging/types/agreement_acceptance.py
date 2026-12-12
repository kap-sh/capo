"""Generated from Smithy shape ``com.amazonaws.endusermessaging#AgreementAcceptance``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_endusermessaging.types.acceptance_id_or_arn
    import capo_endusermessaging.types.acceptance_status
    import capo_endusermessaging.types.agreement
    import capo_endusermessaging.types.agreement_name
    import capo_endusermessaging.types.agreement_version
    import capo_endusermessaging.types.amazon_resource_name
    import capo_endusermessaging.types.aws_account_id
    import capo_endusermessaging.types.aws_region
    import capo_endusermessaging.types.tag_list


class AgreementAcceptance(TypedDict, closed=True):
    acceptance_id: "capo_endusermessaging.types.acceptance_id_or_arn.AcceptanceIdOrArn"
    """<p>The unique identifier of the agreement acceptance.</p>"""
    acceptance_arn: (
        "capo_endusermessaging.types.amazon_resource_name.AmazonResourceName"
    )
    """<p>The Amazon Resource Name (ARN) of the agreement acceptance.</p>"""
    account_id: "capo_endusermessaging.types.aws_account_id.AwsAccountId"
    """<p>The ID of the AWS account that accepted the agreement.</p>"""
    home_region: NotRequired["capo_endusermessaging.types.aws_region.AwsRegion"]
    """<p>The AWS Region where you created the agreement acceptance. Call GetAgreementAcceptance, UpdateAgreementAcceptance, and DeleteAgreementAcceptance for it in this Region.</p>"""
    acceptance_status: "capo_endusermessaging.types.acceptance_status.AcceptanceStatus"
    """<p>The status of the agreement acceptance: ACCEPTED, WITHDRAWN, or REVOKED. Only AWS sets the REVOKED status.</p>"""
    agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName"
    """<p>The name of the agreement that was accepted.</p>"""
    accepted_agreement_version: (
        "capo_endusermessaging.types.agreement_version.AgreementVersion"
    )
    """<p>The version of the agreement that was accepted.</p>"""
    agreement: NotRequired["capo_endusermessaging.types.agreement.Agreement"]
    """<p>The agreement that was accepted. The response includes it only when you request it.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time that the agreement acceptance was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the agreement acceptance was last updated.</p>"""
    tags: NotRequired["capo_endusermessaging.types.tag_list.TagList"]
    """<p>An array of key and value pair tags that you associate with the agreement acceptance.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AgreementAcceptance) -> dict:
    out: dict = {}
    out["acceptanceId"] = value["acceptance_id"]
    out["acceptanceArn"] = value["acceptance_arn"]
    out["accountId"] = value["account_id"]
    if "home_region" in value:
        out["homeRegion"] = value["home_region"]
    import capo_endusermessaging.types.acceptance_status

    out["acceptanceStatus"] = (
        capo_endusermessaging.types.acceptance_status.serialize_json(
            value["acceptance_status"]
        )
    )
    out["agreementName"] = value["agreement_name"]
    out["acceptedAgreementVersion"] = value["accepted_agreement_version"]
    if "agreement" in value:
        import capo_endusermessaging.types.agreement

        out["agreement"] = capo_endusermessaging.types.agreement.serialize_json(
            value["agreement"]
        )
    import capo_endusermessaging.types._prelude.timestamp

    out["createdAt"] = capo_endusermessaging.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_endusermessaging.types._prelude.timestamp

        out["updatedAt"] = (
            capo_endusermessaging.types._prelude.timestamp.serialize_json(
                value["updated_at"]
            )
        )
    if "tags" in value:
        import capo_endusermessaging.types.tag_list

        out["tags"] = capo_endusermessaging.types.tag_list.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> AgreementAcceptance:
    out: AgreementAcceptance = {}  # type: ignore[typeddict-item]
    if data.get("acceptanceId") is not None:
        out["acceptance_id"] = data["acceptanceId"]
    else:
        out["acceptance_id"] = ""
    if data.get("acceptanceArn") is not None:
        out["acceptance_arn"] = data["acceptanceArn"]
    else:
        out["acceptance_arn"] = ""
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("homeRegion") is not None:
        out["home_region"] = data["homeRegion"]
    if data.get("acceptanceStatus") is not None:
        import capo_endusermessaging.types.acceptance_status

        out["acceptance_status"] = (
            capo_endusermessaging.types.acceptance_status.deserialize_json(
                data["acceptanceStatus"]
            )
        )
    else:
        import typing

        out["acceptance_status"] = typing.cast(
            "capo_endusermessaging.types.acceptance_status.AcceptanceStatus", ""
        )
    if data.get("agreementName") is not None:
        out["agreement_name"] = data["agreementName"]
    else:
        out["agreement_name"] = ""
    if data.get("acceptedAgreementVersion") is not None:
        out["accepted_agreement_version"] = data["acceptedAgreementVersion"]
    else:
        out["accepted_agreement_version"] = ""
    if data.get("agreement") is not None:
        import capo_endusermessaging.types.agreement

        out["agreement"] = capo_endusermessaging.types.agreement.deserialize_json(
            data["agreement"]
        )
    if data.get("createdAt") is not None:
        import capo_endusermessaging.types._prelude.timestamp

        out["created_at"] = (
            capo_endusermessaging.types._prelude.timestamp.deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_endusermessaging.types._prelude.timestamp

        out["updated_at"] = (
            capo_endusermessaging.types._prelude.timestamp.deserialize_json(
                data["updatedAt"]
            )
        )
    if data.get("tags") is not None:
        import capo_endusermessaging.types.tag_list

        out["tags"] = capo_endusermessaging.types.tag_list.deserialize_json(
            data["tags"]
        )
    return out


def redact_sensitive(value: AgreementAcceptance) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreement" in value:
        import capo_endusermessaging.types.agreement

        out["agreement"] = capo_endusermessaging.types.agreement.redact_sensitive(
            value["agreement"]
        )
    return out
