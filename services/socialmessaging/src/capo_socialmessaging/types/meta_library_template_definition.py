"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaLibraryTemplateDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_industries
    import capo_socialmessaging.types.meta_library_template_button_list
    import capo_socialmessaging.types.meta_template_body
    import capo_socialmessaging.types.meta_template_body_example_params
    import capo_socialmessaging.types.meta_template_category
    import capo_socialmessaging.types.meta_template_header
    import capo_socialmessaging.types.meta_template_id
    import capo_socialmessaging.types.meta_template_language
    import capo_socialmessaging.types.meta_template_name
    import capo_socialmessaging.types.meta_template_topic
    import capo_socialmessaging.types.meta_template_use_case


class MetaLibraryTemplateDefinition(TypedDict, closed=True):
    template_name: NotRequired[
        "capo_socialmessaging.types.meta_template_name.MetaTemplateName"
    ]
    """<p>The name of the template.</p>"""
    template_language: NotRequired[
        "capo_socialmessaging.types.meta_template_language.MetaTemplateLanguage"
    ]
    """<p>The language code for the template (for example, en_US).</p>"""
    template_category: NotRequired[
        "capo_socialmessaging.types.meta_template_category.MetaTemplateCategory"
    ]
    """<p>The category of the template (for example, UTILITY or MARKETING).</p>"""
    template_topic: NotRequired[
        "capo_socialmessaging.types.meta_template_topic.MetaTemplateTopic"
    ]
    """<p>The topic or subject matter of the template.</p>"""
    template_use_case: NotRequired[
        "capo_socialmessaging.types.meta_template_use_case.MetaTemplateUseCase"
    ]
    """<p>The intended use case for the template.</p>"""
    template_industry: NotRequired[
        "capo_socialmessaging.types.meta_industries.MetaIndustries"
    ]
    """<p>The industries the template is designed for.</p>"""
    template_header: NotRequired[
        "capo_socialmessaging.types.meta_template_header.MetaTemplateHeader"
    ]
    """<p>The header text of the template.</p>"""
    template_body: NotRequired[
        "capo_socialmessaging.types.meta_template_body.MetaTemplateBody"
    ]
    """<p>The body text of the template.</p>"""
    template_buttons: NotRequired[
        "capo_socialmessaging.types.meta_library_template_button_list.MetaLibraryTemplateButtonList"
    ]
    """<p>The buttons included in the template.</p>"""
    template_id: NotRequired[
        "capo_socialmessaging.types.meta_template_id.MetaTemplateId"
    ]
    """<p>The ID of the template in Meta's library.</p>"""
    template_body_example_params: NotRequired[
        "capo_socialmessaging.types.meta_template_body_example_params.MetaTemplateBodyExampleParams"
    ]
    """<p>Example parameter values for the template body, used to demonstrate how dynamic content appears in the template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MetaLibraryTemplateDefinition:
    out: MetaLibraryTemplateDefinition = {}  # type: ignore[typeddict-item]
    if data.get("templateName") is not None:
        out["template_name"] = data["templateName"]
    if data.get("templateLanguage") is not None:
        out["template_language"] = data["templateLanguage"]
    if data.get("templateCategory") is not None:
        out["template_category"] = data["templateCategory"]
    if data.get("templateTopic") is not None:
        out["template_topic"] = data["templateTopic"]
    if data.get("templateUseCase") is not None:
        out["template_use_case"] = data["templateUseCase"]
    if data.get("templateIndustry") is not None:
        import capo_socialmessaging.types.meta_industries

        out["template_industry"] = (
            capo_socialmessaging.types.meta_industries._deserialize_json(
                data["templateIndustry"]
            )
        )
    if data.get("templateHeader") is not None:
        out["template_header"] = data["templateHeader"]
    if data.get("templateBody") is not None:
        out["template_body"] = data["templateBody"]
    if data.get("templateButtons") is not None:
        import capo_socialmessaging.types.meta_library_template_button_list

        out["template_buttons"] = (
            capo_socialmessaging.types.meta_library_template_button_list._deserialize_json(
                data["templateButtons"]
            )
        )
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    if data.get("templateBodyExampleParams") is not None:
        import capo_socialmessaging.types.meta_template_body_example_params

        out["template_body_example_params"] = (
            capo_socialmessaging.types.meta_template_body_example_params._deserialize_json(
                data["templateBodyExampleParams"]
            )
        )
    return out
