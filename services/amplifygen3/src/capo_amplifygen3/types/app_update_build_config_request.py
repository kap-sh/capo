"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppUpdateBuildConfigRequest``."""

from typing_extensions import NotRequired, TypedDict


class AppUpdateBuildConfigRequest(TypedDict, closed=True):
    install_command: NotRequired["str"]
    """<p>The command that installs dependencies during the build.</p>"""
    build_command: NotRequired["str"]
    """<p>The command that builds the application.</p>"""
    root_directory: NotRequired["str"]
    """<p>The directory in the repository that contains the application source.</p>"""
    output_directory: NotRequired["str"]
    """<p>The directory that contains the build output to deploy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppUpdateBuildConfigRequest) -> dict:
    out: dict = {}
    if "install_command" in value:
        out["InstallCommand"] = value["install_command"]
    if "build_command" in value:
        out["BuildCommand"] = value["build_command"]
    if "root_directory" in value:
        out["RootDirectory"] = value["root_directory"]
    if "output_directory" in value:
        out["OutputDirectory"] = value["output_directory"]
    return out


def deserialize_json(data: dict) -> AppUpdateBuildConfigRequest:
    out: AppUpdateBuildConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstallCommand") is not None:
        out["install_command"] = data["InstallCommand"]
    if data.get("BuildCommand") is not None:
        out["build_command"] = data["BuildCommand"]
    if data.get("RootDirectory") is not None:
        out["root_directory"] = data["RootDirectory"]
    if data.get("OutputDirectory") is not None:
        out["output_directory"] = data["OutputDirectory"]
    return out
