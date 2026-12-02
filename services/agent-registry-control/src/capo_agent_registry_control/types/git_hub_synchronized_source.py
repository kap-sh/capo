"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#GitHubSynchronizedSource``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.date_timestamp
    import capo_agent_registry_control.types.git_commit_id
    import capo_agent_registry_control.types.synchronized_source_url


class GitHubSynchronizedSource(TypedDict, closed=True):
    url: "capo_agent_registry_control.types.synchronized_source_url.SynchronizedSourceUrl"
    """<p>The source URL that the registry read.</p>"""
    synchronized_at: "capo_agent_registry_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the registry read the source.</p>"""
    commit_id: "capo_agent_registry_control.types.git_commit_id.GitCommitId"
    """<p>The commit that the source's branch or tag pointed to when the registry read it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GitHubSynchronizedSource) -> dict:
    out: dict = {}
    out["url"] = value["url"]
    import capo_agent_registry_control.types.date_timestamp

    out["synchronizedAt"] = (
        capo_agent_registry_control.types.date_timestamp.serialize_json(
            value["synchronized_at"]
        )
    )
    out["commitId"] = value["commit_id"]
    return out


def deserialize_json(data: dict) -> GitHubSynchronizedSource:
    out: GitHubSynchronizedSource = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    else:
        out["url"] = ""
    if data.get("synchronizedAt") is not None:
        import capo_agent_registry_control.types.date_timestamp

        out["synchronized_at"] = (
            capo_agent_registry_control.types.date_timestamp.deserialize_json(
                data["synchronizedAt"]
            )
        )
    else:
        import datetime

        out["synchronized_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    else:
        out["commit_id"] = ""
    return out


def redact_sensitive(value: GitHubSynchronizedSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "url" in value:
        out["url"] = "*** Sensitive Data Redacted ***"
    return out
