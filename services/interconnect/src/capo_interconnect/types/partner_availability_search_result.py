"""Generated from Smithy shape ``com.amazonaws.interconnect#PartnerAvailabilitySearchResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_interconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_interconnect.types.address
    import capo_interconnect.types.bandwidth_list
    import capo_interconnect.types.estimated_installation_time
    import capo_interconnect.types.port_type_list


class PartnerAvailabilitySearchResult(TypedDict, closed=True):
    partner_id: "str"
    """<p>The identifier of the partner.</p>"""
    partner_name: "str"
    """<p>The name of the partner.</p>"""
    canonical_address: "capo_interconnect.types.address.Address"
    """<p>The <a>Address</a> as standardized by the partner.</p>"""
    available_bandwidths: "capo_interconnect.types.bandwidth_list.BandwidthList"
    """<p>The bandwidths the partner offers at the address.</p>"""
    status: "str"
    """<p>The partner's coverage at the address. Possible values:</p> <ul> <li> <p> <code>ON_NET</code> – The address is on the partner's network.</p> </li> <li> <p> <code>NEAR_BY_FACILITY</code> – The partner has a facility near the address.</p> </li> <li> <p> <code>AVAILABLE</code> – The partner can provide connectivity at the address.</p> </li> <li> <p> <code>NOT_AVAILABLE</code> – The partner cannot provide connectivity at the address.</p> </li> </ul>"""
    estimated_installation_time: NotRequired[
        "capo_interconnect.types.estimated_installation_time.EstimatedInstallationTime"
    ]
    """<p>The <a>EstimatedInstallationTime</a> for the partner to install connectivity at the address.</p>"""
    port_types: NotRequired["capo_interconnect.types.port_type_list.PortTypeList"]
    """<p>The port types the partner offers at the address.</p>"""
    sla: NotRequired["float"]
    """<p>The partner's service level agreement (SLA), as an availability percentage. For example, <code>99.95</code>.</p>"""
    partner_portal: NotRequired["str"]
    """<p>A link to the partner's portal, where you can order connectivity at the address.</p>"""
    more_information_uri: NotRequired["str"]
    """<p>A link to more information from the partner about connectivity at the address.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PartnerAvailabilitySearchResult) -> dict:
    out: dict = {}
    out["partnerId"] = value["partner_id"]
    out["partnerName"] = value["partner_name"]
    import capo_interconnect.types.address

    out["canonicalAddress"] = capo_interconnect.types.address.serialize_aws_json_1_0(
        value["canonical_address"]
    )
    import capo_interconnect.types.bandwidth_list

    out["availableBandwidths"] = (
        capo_interconnect.types.bandwidth_list.serialize_aws_json_1_0(
            value["available_bandwidths"]
        )
    )
    out["status"] = value["status"]
    if "estimated_installation_time" in value:
        import capo_interconnect.types.estimated_installation_time

        out["estimatedInstallationTime"] = (
            capo_interconnect.types.estimated_installation_time.serialize_aws_json_1_0(
                value["estimated_installation_time"]
            )
        )
    if "port_types" in value:
        import capo_interconnect.types.port_type_list

        out["portTypes"] = (
            capo_interconnect.types.port_type_list.serialize_aws_json_1_0(
                value["port_types"]
            )
        )
    if "sla" in value:
        out["sla"] = (
            "NaN"
            if value["sla"] != value["sla"]
            else "Infinity"
            if value["sla"] == float("inf")
            else "-Infinity"
            if value["sla"] == float("-inf")
            else value["sla"]
        )
    if "partner_portal" in value:
        out["partnerPortal"] = value["partner_portal"]
    if "more_information_uri" in value:
        out["moreInformationUri"] = value["more_information_uri"]
    return out


def deserialize_aws_json_1_0(data: dict) -> PartnerAvailabilitySearchResult:
    out: PartnerAvailabilitySearchResult = {}  # type: ignore[typeddict-item]
    if data.get("partnerId") is not None:
        out["partner_id"] = data["partnerId"]
    else:
        out["partner_id"] = ""
    if data.get("partnerName") is not None:
        out["partner_name"] = data["partnerName"]
    else:
        out["partner_name"] = ""
    if data.get("canonicalAddress") is not None:
        import capo_interconnect.types.address

        out["canonical_address"] = (
            capo_interconnect.types.address.deserialize_aws_json_1_0(
                data["canonicalAddress"]
            )
        )
    else:
        raise DeserializationError(
            "PartnerAvailabilitySearchResult.canonical_address required"
        )
    if data.get("availableBandwidths") is not None:
        import capo_interconnect.types.bandwidth_list

        out["available_bandwidths"] = (
            capo_interconnect.types.bandwidth_list.deserialize_aws_json_1_0(
                data["availableBandwidths"]
            )
        )
    else:
        out["available_bandwidths"] = []
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("estimatedInstallationTime") is not None:
        import capo_interconnect.types.estimated_installation_time

        out["estimated_installation_time"] = (
            capo_interconnect.types.estimated_installation_time.deserialize_aws_json_1_0(
                data["estimatedInstallationTime"]
            )
        )
    if data.get("portTypes") is not None:
        import capo_interconnect.types.port_type_list

        out["port_types"] = (
            capo_interconnect.types.port_type_list.deserialize_aws_json_1_0(
                data["portTypes"]
            )
        )
    if data.get("sla") is not None:
        out["sla"] = float(data["sla"])
    if data.get("partnerPortal") is not None:
        out["partner_portal"] = data["partnerPortal"]
    if data.get("moreInformationUri") is not None:
        out["more_information_uri"] = data["moreInformationUri"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PartnerAvailabilitySearchResult) -> dict:
    out: dict = {}
    out["partnerId"] = value["partner_id"]
    out["partnerName"] = value["partner_name"]
    import capo_interconnect.types.address

    out["canonicalAddress"] = capo_interconnect.types.address.serialize_cbor(
        value["canonical_address"]
    )
    import capo_interconnect.types.bandwidth_list

    out["availableBandwidths"] = capo_interconnect.types.bandwidth_list.serialize_cbor(
        value["available_bandwidths"]
    )
    out["status"] = value["status"]
    if "estimated_installation_time" in value:
        import capo_interconnect.types.estimated_installation_time

        out["estimatedInstallationTime"] = (
            capo_interconnect.types.estimated_installation_time.serialize_cbor(
                value["estimated_installation_time"]
            )
        )
    if "port_types" in value:
        import capo_interconnect.types.port_type_list

        out["portTypes"] = capo_interconnect.types.port_type_list.serialize_cbor(
            value["port_types"]
        )
    if "sla" in value:
        out["sla"] = value["sla"]
    if "partner_portal" in value:
        out["partnerPortal"] = value["partner_portal"]
    if "more_information_uri" in value:
        out["moreInformationUri"] = value["more_information_uri"]
    return out


def deserialize_cbor(data: dict) -> PartnerAvailabilitySearchResult:
    out: PartnerAvailabilitySearchResult = {}  # type: ignore[typeddict-item]
    if data.get("partnerId") is not None:
        out["partner_id"] = data["partnerId"]
    else:
        out["partner_id"] = ""
    if data.get("partnerName") is not None:
        out["partner_name"] = data["partnerName"]
    else:
        out["partner_name"] = ""
    if data.get("canonicalAddress") is not None:
        import capo_interconnect.types.address

        out["canonical_address"] = capo_interconnect.types.address.deserialize_cbor(
            data["canonicalAddress"]
        )
    else:
        raise DeserializationError(
            "PartnerAvailabilitySearchResult.canonical_address required"
        )
    if data.get("availableBandwidths") is not None:
        import capo_interconnect.types.bandwidth_list

        out["available_bandwidths"] = (
            capo_interconnect.types.bandwidth_list.deserialize_cbor(
                data["availableBandwidths"]
            )
        )
    else:
        out["available_bandwidths"] = []
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("estimatedInstallationTime") is not None:
        import capo_interconnect.types.estimated_installation_time

        out["estimated_installation_time"] = (
            capo_interconnect.types.estimated_installation_time.deserialize_cbor(
                data["estimatedInstallationTime"]
            )
        )
    if data.get("portTypes") is not None:
        import capo_interconnect.types.port_type_list

        out["port_types"] = capo_interconnect.types.port_type_list.deserialize_cbor(
            data["portTypes"]
        )
    if data.get("sla") is not None:
        out["sla"] = float(data["sla"])
    if data.get("partnerPortal") is not None:
        out["partner_portal"] = data["partnerPortal"]
    if data.get("moreInformationUri") is not None:
        out["more_information_uri"] = data["moreInformationUri"]
    return out


def redact_sensitive(value: PartnerAvailabilitySearchResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "canonical_address" in value:
        out["canonical_address"] = "*** Sensitive Data Redacted ***"
    return out
