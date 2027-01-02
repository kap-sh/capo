"""Generated from Smithy shape ``com.amazonaws.workspacesweb#Category``."""

from typing import Literal, TypeAlias, cast

Category: TypeAlias = Literal[
    "Cults",
    "Gambling",
    "Nudity",
    "Pornography",
    "SexEducation",
    "Tasteless",
    "Violence",
    "DownloadSites",
    "ImageSharing",
    "PeerToPeer",
    "StreamingMediaAndDownloads",
    "GenerativeAI",
    "CriminalActivity",
    "Hacking",
    "HateAndIntolerance",
    "IllegalDrug",
    "IllegalSoftware",
    "SchoolCheating",
    "SelfHarm",
    "Weapons",
    "Chat",
    "Games",
    "InstantMessaging",
    "ProfessionalNetwork",
    "SocialNetworking",
    "WebBasedEmail",
    "ParkedDomains",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Category) -> str:
    return value


def _deserialize_json(data: str) -> Category:
    return cast(Category, data)
