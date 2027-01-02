"""Generated from Smithy shape ``com.amazonaws.securityagent#VerificationScript``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.verification_script_env_var_list


class VerificationScript(TypedDict, closed=True):
    script_type: NotRequired["str"]
    """<p>The type of script. Valid values are python and bash.</p>"""
    script_url: NotRequired["str"]
    """<p>URL to download the verification script.</p>"""
    instructions: NotRequired["str"]
    """<p>Instructions for running the verification script, including prerequisites and how to interpret results.</p>"""
    env_vars: NotRequired[
        "capo_securityagent.types.verification_script_env_var_list.VerificationScriptEnvVarList"
    ]
    """<p>The list of environment variables required to run the verification script.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VerificationScript:
    out: VerificationScript = {}  # type: ignore[typeddict-item]
    if data.get("scriptType") is not None:
        out["script_type"] = data["scriptType"]
    if data.get("scriptUrl") is not None:
        out["script_url"] = data["scriptUrl"]
    if data.get("instructions") is not None:
        out["instructions"] = data["instructions"]
    if data.get("envVars") is not None:
        import capo_securityagent.types.verification_script_env_var_list

        out["env_vars"] = (
            capo_securityagent.types.verification_script_env_var_list._deserialize_json(
                data["envVars"]
            )
        )
    return out
