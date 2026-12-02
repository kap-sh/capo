"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppBuildConfig``."""

from typing_extensions import NotRequired, TypedDict


class AppBuildConfig(TypedDict, closed=True):
    install_command: "str"
    """<p>The command that installs dependencies during the build.</p>"""
    build_command: "str"
    """<p>The command that builds the application.</p>"""
    root_directory: NotRequired["str"]
    """<p>The directory in the repository that contains the application source.</p>"""
    output_directory: "str"
    """<p>The directory that contains the build output to deploy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppBuildConfig) -> dict:
    out: dict = {}
    out["InstallCommand"] = value["install_command"]
    out["BuildCommand"] = value["build_command"]
    if "root_directory" in value:
        out["RootDirectory"] = value["root_directory"]
    out["OutputDirectory"] = value["output_directory"]
    return out


def deserialize_json(data: dict) -> AppBuildConfig:
    out: AppBuildConfig = {}  # type: ignore[typeddict-item]
    if data.get("InstallCommand") is not None:
        out["install_command"] = data["InstallCommand"]
    else:
        out["install_command"] = ""
    if data.get("BuildCommand") is not None:
        out["build_command"] = data["BuildCommand"]
    else:
        out["build_command"] = ""
    if data.get("RootDirectory") is not None:
        out["root_directory"] = data["RootDirectory"]
    if data.get("OutputDirectory") is not None:
        out["output_directory"] = data["OutputDirectory"]
    else:
        out["output_directory"] = ""
    return out
