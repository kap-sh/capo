"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#TipConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.tip_status
    import capo_rolesanywhere.types.tip_subject_source
    import capo_rolesanywhere.types.tip_subject_type


class TipConfiguration(TypedDict, closed=True):
    status: "capo_rolesanywhere.types.tip_status.TipStatus"
    """<p>Specifies whether you use trusted identity propagation (TIP) for the profile. This field supports the following values:</p> <ul> <li> <p> <code>ENABLED</code> – Sessions from the profile include the <code>aws:OriginIdentity</code> condition keys.</p> </li> <li> <p> <code>DISABLED</code> – Sessions from the profile don't include these keys.</p> </li> </ul>"""
    subject_type: NotRequired[
        "capo_rolesanywhere.types.tip_subject_type.TipSubjectType"
    ]
    """<p>Specifies whether the certificates for the profile identify workloads or people. This field supports the following values:</p> <ul> <li> <p> <code>workload</code> – The certificates identify workloads.</p> </li> <li> <p> <code>user</code> – The certificates identify people.</p> </li> </ul> <p>Sessions include the value in <code>aws:OriginIdentity/SubjectType</code>. If you omit this field, sessions don't include that key.</p>"""
    subject_source: NotRequired[
        "capo_rolesanywhere.types.tip_subject_source.TipSubjectSource"
    ]
    """<p>The certificate field whose value becomes the subject, <code>aws:OriginIdentity/Subject</code>. This field supports the following values:</p> <ul> <li> <p> <code>x509Subject/CN</code> (default) – The common name (CN) in the certificate's Subject.</p> </li> <li> <p> <code>x509SAN/URI</code> – The first URI in the certificate's Subject Alternative Name (SAN) extension.</p> </li> </ul> <p>The profile's attribute mappings must include a rule for this field, and the default attribute mappings include one for each value. If the certificate has no value for the field, <code>CreateSession</code> denies the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TipConfiguration) -> dict:
    out: dict = {}
    out["status"] = value["status"]
    if "subject_type" in value:
        out["subjectType"] = value["subject_type"]
    if "subject_source" in value:
        out["subjectSource"] = value["subject_source"]
    return out


def _deserialize_json(data: dict) -> TipConfiguration:
    out: TipConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    else:
        out["status"] = ""
    if data.get("subjectType") is not None:
        out["subject_type"] = data["subjectType"]
    if data.get("subjectSource") is not None:
        out["subject_source"] = data["subjectSource"]
    return out
