"""Generated from Smithy shape ``com.amazonaws.inspector2#SearchVulnerabilitiesFilterCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.vuln_id_list


class SearchVulnerabilitiesFilterCriteria(TypedDict, closed=True):
    vulnerability_ids: "capo_inspector2.types.vuln_id_list.VulnIdList"
    """<p>The IDs for specific vulnerabilities.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchVulnerabilitiesFilterCriteria) -> dict:
    out: dict = {}
    import capo_inspector2.types.vuln_id_list

    out["vulnerabilityIds"] = capo_inspector2.types.vuln_id_list._serialize_json(
        value["vulnerability_ids"]
    )
    return out
