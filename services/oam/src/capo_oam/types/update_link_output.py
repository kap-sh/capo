"""Generated from Smithy shape ``com.amazonaws.oam#UpdateLinkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_oam.types.label_template
    import capo_oam.types.link_configuration
    import capo_oam.types.resource_types_output
    import capo_oam.types.tag_map_output


class UpdateLinkOutput(TypedDict, closed=True):
    arn: NotRequired["str"]
    """<p>The ARN of the link that you have updated.</p>"""
    id: NotRequired["str"]
    """<p>The random ID string that Amazon Web Services generated as part of the sink ARN.</p>"""
    label: NotRequired["str"]
    """<p>The label assigned to this link, with the variables resolved to their actual values.</p>"""
    label_template: NotRequired["capo_oam.types.label_template.LabelTemplate"]
    """<p>The exact label template that was specified when the link was created, with the template variables not resolved.</p>"""
    resource_types: NotRequired[
        "capo_oam.types.resource_types_output.ResourceTypesOutput"
    ]
    """<p>The resource types now supported by this link.</p>"""
    sink_arn: NotRequired["str"]
    """<p>The ARN of the sink that is used for this link.</p>"""
    tags: NotRequired["capo_oam.types.tag_map_output.TagMapOutput"]
    """<p>The tags assigned to the link.</p>"""
    link_configuration: NotRequired[
        "capo_oam.types.link_configuration.LinkConfiguration"
    ]
    """<p>This structure includes filters that specify which metric namespaces and which log groups are shared from the source account to the monitoring account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateLinkOutput:
    out: UpdateLinkOutput = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("LabelTemplate") is not None:
        out["label_template"] = data["LabelTemplate"]
    if data.get("ResourceTypes") is not None:
        import capo_oam.types.resource_types_output

        out["resource_types"] = capo_oam.types.resource_types_output._deserialize_json(
            data["ResourceTypes"]
        )
    if data.get("SinkArn") is not None:
        out["sink_arn"] = data["SinkArn"]
    if data.get("Tags") is not None:
        import capo_oam.types.tag_map_output

        out["tags"] = capo_oam.types.tag_map_output._deserialize_json(data["Tags"])
    if data.get("LinkConfiguration") is not None:
        import capo_oam.types.link_configuration

        out["link_configuration"] = capo_oam.types.link_configuration._deserialize_json(
            data["LinkConfiguration"]
        )
    return out
