"""Generated from Smithy shape ``com.amazonaws.route53domains#NameserverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route_53_domains.types.nameserver

NameserverList: TypeAlias = list["capo_route_53_domains.types.nameserver.Nameserver"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NameserverList) -> list:
    import capo_route_53_domains.types.nameserver

    out: list = []
    for item in value:
        out.append(capo_route_53_domains.types.nameserver._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> NameserverList:
    import capo_route_53_domains.types.nameserver

    out: NameserverList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route_53_domains.types.nameserver._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NameserverList) -> list:
    import capo_route_53_domains.types.nameserver

    out: list = []
    for item in value:
        out.append(capo_route_53_domains.types.nameserver._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> NameserverList:
    import capo_route_53_domains.types.nameserver

    out: NameserverList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_route_53_domains.types.nameserver._deserialize_cbor(item))
    return out
