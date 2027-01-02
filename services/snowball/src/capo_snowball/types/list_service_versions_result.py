"""Generated from Smithy shape ``com.amazonaws.snowball#ListServiceVersionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_snowball.types.dependent_service_list
    import capo_snowball.types.service_name
    import capo_snowball.types.service_version_list
    import capo_snowball.types.string


class ListServiceVersionsResult(TypedDict, closed=True):
    service_versions: "capo_snowball.types.service_version_list.ServiceVersionList"
    """<p>A list of supported versions.</p>"""
    service_name: "capo_snowball.types.service_name.ServiceName"
    """<p>The name of the service for which the system provided supported versions.</p>"""
    dependent_services: NotRequired[
        "capo_snowball.types.dependent_service_list.DependentServiceList"
    ]
    """<p>A list of names and versions of dependant services of the service for which the system provided supported versions.</p>"""
    next_token: NotRequired["capo_snowball.types.string.String"]
    """<p>Because HTTP requests are stateless, this is the starting point of the next list of returned <code>ListServiceVersionsResult</code> results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListServiceVersionsResult:
    out: ListServiceVersionsResult = {}  # type: ignore[typeddict-item]
    if data.get("ServiceVersions") is not None:
        import capo_snowball.types.service_version_list

        out["service_versions"] = (
            capo_snowball.types.service_version_list._deserialize_aws_json_1_1(
                data["ServiceVersions"]
            )
        )
    else:
        out["service_versions"] = []
    if data.get("ServiceName") is not None:
        import capo_snowball.types.service_name

        out["service_name"] = (
            capo_snowball.types.service_name._deserialize_aws_json_1_1(
                data["ServiceName"]
            )
        )
    else:
        import typing

        out["service_name"] = typing.cast(
            "capo_snowball.types.service_name.ServiceName", ""
        )
    if data.get("DependentServices") is not None:
        import capo_snowball.types.dependent_service_list

        out["dependent_services"] = (
            capo_snowball.types.dependent_service_list._deserialize_aws_json_1_1(
                data["DependentServices"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListServiceVersionsResult:
    out: ListServiceVersionsResult = {}  # type: ignore[typeddict-item]
    if data.get("ServiceVersions") is not None:
        import capo_snowball.types.service_version_list

        out["service_versions"] = (
            capo_snowball.types.service_version_list._deserialize_cbor(
                data["ServiceVersions"]
            )
        )
    else:
        out["service_versions"] = []
    if data.get("ServiceName") is not None:
        import capo_snowball.types.service_name

        out["service_name"] = capo_snowball.types.service_name._deserialize_cbor(
            data["ServiceName"]
        )
    else:
        import typing

        out["service_name"] = typing.cast(
            "capo_snowball.types.service_name.ServiceName", ""
        )
    if data.get("DependentServices") is not None:
        import capo_snowball.types.dependent_service_list

        out["dependent_services"] = (
            capo_snowball.types.dependent_service_list._deserialize_cbor(
                data["DependentServices"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
