"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetOperatorAppOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.iam_auth_configuration
    import capo_devops_agent.types.idc_auth_configuration
    import capo_devops_agent.types.idp_auth_configuration
    import capo_devops_agent.types.operator_app_url


class GetOperatorAppOutput(TypedDict, closed=True):
    operator_app_url: NotRequired[
        "capo_devops_agent.types.operator_app_url.OperatorAppUrl"
    ]
    """<p>The URL for operators to access the Operator App</p>"""
    iam: NotRequired[
        "capo_devops_agent.types.iam_auth_configuration.IamAuthConfiguration"
    ]
    idc: NotRequired[
        "capo_devops_agent.types.idc_auth_configuration.IdcAuthConfiguration"
    ]
    idp: NotRequired[
        "capo_devops_agent.types.idp_auth_configuration.IdpAuthConfiguration"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOperatorAppOutput:
    out: GetOperatorAppOutput = {}  # type: ignore[typeddict-item]
    if data.get("operatorAppUrl") is not None:
        out["operator_app_url"] = data["operatorAppUrl"]
    if data.get("iam") is not None:
        import capo_devops_agent.types.iam_auth_configuration

        out["iam"] = capo_devops_agent.types.iam_auth_configuration._deserialize_json(
            data["iam"]
        )
    if data.get("idc") is not None:
        import capo_devops_agent.types.idc_auth_configuration

        out["idc"] = capo_devops_agent.types.idc_auth_configuration._deserialize_json(
            data["idc"]
        )
    if data.get("idp") is not None:
        import capo_devops_agent.types.idp_auth_configuration

        out["idp"] = capo_devops_agent.types.idp_auth_configuration._deserialize_json(
            data["idp"]
        )
    return out
