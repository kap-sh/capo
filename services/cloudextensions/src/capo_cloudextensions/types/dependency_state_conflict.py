"""Generated from Smithy shape ``com.amazonaws.cloudextensions#DependencyStateConflict``."""

from typing_extensions import NotRequired, TypedDict


class DependencyStateConflict(TypedDict, closed=True):
    dependency: NotRequired["str"]
    """The dependency causing the conflict."""
    identifier: NotRequired["str"]
    """An identifier for the conflicting dependency."""
    state: NotRequired["str"]
    """The state of the dependency that conflicts with the request."""
    problem: NotRequired["str"]
    """The problem caused by the dependency's state."""


# --- restJson1 ser/de ---
def serialize_json(value: DependencyStateConflict) -> dict:
    out: dict = {}
    if "dependency" in value:
        out["dependency"] = value["dependency"]
    if "identifier" in value:
        out["identifier"] = value["identifier"]
    if "state" in value:
        out["state"] = value["state"]
    if "problem" in value:
        out["problem"] = value["problem"]
    return out


def deserialize_json(data: dict) -> DependencyStateConflict:
    out: DependencyStateConflict = {}  # type: ignore[typeddict-item]
    if data.get("dependency") is not None:
        out["dependency"] = data["dependency"]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    if data.get("state") is not None:
        out["state"] = data["state"]
    if data.get("problem") is not None:
        out["problem"] = data["problem"]
    return out
