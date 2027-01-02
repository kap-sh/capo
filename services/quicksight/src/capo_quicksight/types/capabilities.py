"""Generated from Smithy shape ``com.amazonaws.quicksight#Capabilities``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.capability_state


class Capabilities(TypedDict, closed=True):
    export_to_csv: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to export to CSV files from the UI.</p>"""
    export_to_excel: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to export to Excel files from the UI.</p>"""
    export_to_pdf: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to export to PDF files from the UI.</p>"""
    print_reports: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to print reports.</p>"""
    create_and_update_themes: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to export to Create and Update themes.</p>"""
    add_or_run_anomaly_detection_for_analyses: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to add or run anomaly detection.</p>"""
    share_analyses: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share analyses.</p>"""
    create_and_update_datasets: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update datasets.</p>"""
    share_datasets: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share datasets.</p>"""
    subscribe_dashboard_email_reports: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to subscribe to email reports.</p>"""
    create_and_update_dashboard_email_reports: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update email reports.</p>"""
    share_dashboards: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share dashboards.</p>"""
    create_and_update_threshold_alerts: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update threshold alerts.</p>"""
    rename_shared_folders: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to rename shared folders.</p>"""
    create_shared_folders: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create shared folders.</p>"""
    create_and_update_data_sources: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update data sources.</p>"""
    share_data_sources: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share data sources.</p>"""
    view_account_spice_capacity: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to view account SPICE capacity.</p>"""
    create_spice_dataset: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create a SPICE dataset.</p>"""
    export_to_pdf_in_scheduled_reports: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to export to PDF files in scheduled email reports.</p>"""
    export_to_csv_in_scheduled_reports: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to export to CSV files in scheduled email reports.</p>"""
    export_to_excel_in_scheduled_reports: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to export to Excel files in scheduled email reports.</p>"""
    include_content_in_scheduled_reports_email: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to include content in scheduled email reports.</p>"""
    dashboard: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform dashboard-related actions.</p>"""
    analysis: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform analysis-related actions.</p>"""
    automate: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform automate-related actions.</p>"""
    flow: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform flow-related actions.</p>"""
    apps: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform apps-related actions.</p>"""
    create_and_update_apps: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create or update apps.</p>"""
    share_apps: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to share apps with other users.</p>"""
    invoke_apps_ai_inference: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to add and invoke AI inference in new and existing apps.</p>"""
    access_apps_native_data_store: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to access the native data store for new and existing apps.</p>"""
    publish_without_approval: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to enable approvals for flow share.</p>"""
    use_bedrock_models: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Bedrock models for general knowledge step in flows.</p>"""
    perform_flow_ui_task: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use UI Agent step to perform tasks on public websites.</p>"""
    approve_flow_share_requests: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to review and approve sharing requests of Flows.</p>"""
    use_agent_web_search: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use internet to enhance results in Chat Agents, Flows, and Quick Research. Web search queries will be processed securely in an Amazon Web Services region <code>us-east-1</code>.</p>"""
    knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use knowledge bases to specify content from external applications.</p>"""
    create_and_update_knowledge_bases: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_knowledge_bases: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_point_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_share_point_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_share_point_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_share_point_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    google_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_google_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_google_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_google_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    web_crawler_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_web_crawler_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_web_crawler_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_web_crawler_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    s3_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_s3_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_s3_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_s3_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    confluence_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_confluence_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_confluence_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_confluence_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    one_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_one_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_one_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_one_drive_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    q_business_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_q_business_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_q_business_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_q_business_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    bedrock_managed_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_bedrock_managed_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_bedrock_managed_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_bedrock_managed_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    box_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_box_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_box_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_box_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    idc_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    create_and_update_idc_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    share_idc_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    use_idc_knowledge_base: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions in external services through Action connectors. Actions allow users to interact with third-party systems.</p>"""
    generic_http_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using REST API connection connectors.</p>"""
    create_and_update_generic_http_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update REST API connection actions.</p>"""
    share_generic_http_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share REST API connection actions.</p>"""
    use_generic_http_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use REST API connection actions.</p>"""
    asana_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Asana connectors.</p>"""
    create_and_update_asana_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Asana actions.</p>"""
    share_asana_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Asana actions.</p>"""
    use_asana_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Asana actions.</p>"""
    slack_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Slack connectors.</p>"""
    create_and_update_slack_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Slack actions.</p>"""
    share_slack_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Slack actions.</p>"""
    use_slack_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Slack actions.</p>"""
    service_now_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using ServiceNow connectors.</p>"""
    create_and_update_service_now_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update ServiceNow actions.</p>"""
    share_service_now_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share ServiceNow actions.</p>"""
    use_service_now_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use ServiceNow actions.</p>"""
    salesforce_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Salesforce connectors.</p>"""
    create_and_update_salesforce_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Salesforce actions.</p>"""
    share_salesforce_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Salesforce actions.</p>"""
    use_salesforce_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Salesforce actions.</p>"""
    ms_exchange_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Microsoft Outlook connectors.</p>"""
    create_and_update_ms_exchange_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Microsoft Outlook actions.</p>"""
    share_ms_exchange_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Microsoft Outlook actions.</p>"""
    use_ms_exchange_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Microsoft Outlook actions.</p>"""
    pager_duty_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using PagerDuty Advance connectors.</p>"""
    create_and_update_pager_duty_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update PagerDuty Advance actions.</p>"""
    share_pager_duty_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share PagerDuty Advance actions.</p>"""
    use_pager_duty_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use PagerDuty Advance actions.</p>"""
    jira_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Jira connectors.</p>"""
    create_and_update_jira_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Jira actions.</p>"""
    share_jira_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Jira actions.</p>"""
    use_jira_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Jira actions.</p>"""
    confluence_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Atlassian Confluence Cloud connectors.</p>"""
    create_and_update_confluence_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Atlassian Confluence Cloud actions.</p>"""
    share_confluence_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Atlassian Confluence Cloud actions.</p>"""
    use_confluence_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Atlassian Confluence Cloud actions.</p>"""
    one_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Microsoft OneDrive connectors.</p>"""
    create_and_update_one_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Microsoft OneDrive actions.</p>"""
    share_one_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Microsoft OneDrive actions.</p>"""
    use_one_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Microsoft OneDrive actions.</p>"""
    share_point_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Microsoft SharePoint Online connectors.</p>"""
    create_and_update_share_point_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Microsoft SharePoint Online actions.</p>"""
    share_share_point_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Microsoft SharePoint Online actions.</p>"""
    use_share_point_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Microsoft SharePoint Online actions.</p>"""
    ms_teams_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Microsoft Teams connectors.</p>"""
    create_and_update_ms_teams_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Microsoft Teams actions.</p>"""
    share_ms_teams_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Microsoft Teams actions.</p>"""
    use_ms_teams_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Microsoft Teams actions.</p>"""
    google_calendar_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Calendar connectors.</p>"""
    create_and_update_google_calendar_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Calendar actions.</p>"""
    share_google_calendar_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Calendar actions.</p>"""
    use_google_calendar_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Calendar actions.</p>"""
    zendesk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Zendesk connectors.</p>"""
    create_and_update_zendesk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Zendesk actions.</p>"""
    share_zendesk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Zendesk actions.</p>"""
    use_zendesk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Zendesk actions.</p>"""
    smartsheet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Smartsheet connectors.</p>"""
    create_and_update_smartsheet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Smartsheet actions.</p>"""
    share_smartsheet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Smartsheet actions.</p>"""
    use_smartsheet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Smartsheet actions.</p>"""
    sap_business_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using SAP Business Partner connectors.</p>"""
    create_and_update_sap_business_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update SAP Business Partner actions.</p>"""
    share_sap_business_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SAP Business Partner actions.</p>"""
    use_sap_business_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use SAP Business Partner actions.</p>"""
    sap_product_master_data_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using SAP Product Master connectors.</p>"""
    create_and_update_sap_product_master_data_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update SAP Product Master actions.</p>"""
    share_sap_product_master_data_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SAP Product Master actions.</p>"""
    use_sap_product_master_data_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use SAP Product Master actions.</p>"""
    sap_physical_inventory_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using SAP Physical Inventory connectors.</p>"""
    create_and_update_sap_physical_inventory_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update SAP Physical Inventory actions.</p>"""
    share_sap_physical_inventory_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SAP Physical Inventory actions.</p>"""
    use_sap_physical_inventory_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use SAP Physical Inventory actions.</p>"""
    sap_bill_of_material_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using SAP Bill of Materials connectors.</p>"""
    create_and_update_sap_bill_of_material_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update SAP Bill of Materials actions.</p>"""
    share_sap_bill_of_material_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SAP Bill of Materials actions.</p>"""
    use_sap_bill_of_material_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use SAP Bill of Materials actions.</p>"""
    sap_material_stock_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using SAP Material Stock connectors.</p>"""
    create_and_update_sap_material_stock_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update SAP Material Stock actions.</p>"""
    share_sap_material_stock_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SAP Material Stock actions.</p>"""
    use_sap_material_stock_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use SAP Material Stock actions.</p>"""
    fact_set_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using FactSet connectors.</p>"""
    create_and_update_fact_set_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update FactSet actions.</p>"""
    share_fact_set_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share FactSet actions.</p>"""
    use_fact_set_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use FactSet actions.</p>"""
    amazon_s_three_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Amazon S3 connectors.</p>"""
    create_and_update_amazon_s_three_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Amazon S3 actions.</p>"""
    share_amazon_s_three_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon S3 actions.</p>"""
    use_amazon_s_three_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon S3 actions.</p>"""
    textract_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Textract connectors.</p>"""
    create_and_update_textract_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Textract actions.</p>"""
    share_textract_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Textract actions.</p>"""
    use_textract_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Textract actions.</p>"""
    comprehend_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Comprehend connectors.</p>"""
    create_and_update_comprehend_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Comprehend actions.</p>"""
    share_comprehend_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Comprehend actions.</p>"""
    use_comprehend_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Comprehend actions.</p>"""
    comprehend_medical_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Comprehend Medical connectors.</p>"""
    create_and_update_comprehend_medical_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Comprehend Medical actions.</p>"""
    share_comprehend_medical_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Comprehend Medical actions.</p>"""
    use_comprehend_medical_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Comprehend Medical actions.</p>"""
    amazon_bedrock_ars_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Bedrock Agent connectors.</p>"""
    create_and_update_amazon_bedrock_ars_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Bedrock Agent actions.</p>"""
    share_amazon_bedrock_ars_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Bedrock Agent actions.</p>"""
    use_amazon_bedrock_ars_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Bedrock Agent actions.</p>"""
    amazon_bedrock_fs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Bedrock Runtime connectors.</p>"""
    create_and_update_amazon_bedrock_fs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Bedrock Runtime actions.</p>"""
    share_amazon_bedrock_fs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Bedrock Runtime actions.</p>"""
    use_amazon_bedrock_fs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Bedrock Runtime actions.</p>"""
    amazon_bedrock_krs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Bedrock Data Automation Runtime connectors.</p>"""
    create_and_update_amazon_bedrock_krs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Bedrock Data Automation Runtime actions.</p>"""
    share_amazon_bedrock_krs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Bedrock Data Automation Runtime actions.</p>"""
    use_amazon_bedrock_krs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Bedrock Data Automation Runtime actions.</p>"""
    mcp_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Model Context Protocol connectors.</p>"""
    create_and_update_mcp_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Model Context Protocol actions.</p>"""
    share_mcp_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Model Context Protocol actions.</p>"""
    use_mcp_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Model Context Protocol actions.</p>"""
    local_mcp_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and use local Model Context Protocol (MCP) actions. This capability includes <code>CreateAndUpdateLocalMCPAction</code> and <code>UseLocalMCPAction</code>.</p>"""
    create_and_update_local_mcp_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update local Model Context Protocol (MCP) server configurations. Denying this capability does not by itself deny use of previously configured local MCP servers.</p>"""
    use_local_mcp_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to start local Model Context Protocol (MCP) servers and use their actions, including actions from previously configured local MCP servers.</p>"""
    open_api_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using OpenAPI Specification connectors.</p>"""
    create_and_update_open_api_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update OpenAPI Specification actions.</p>"""
    share_open_api_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share OpenAPI Specification actions.</p>"""
    use_open_api_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use OpenAPI Specification actions.</p>"""
    sand_pgmi_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using S&P Global Market Intelligence connectors.</p>"""
    create_and_update_sand_pgmi_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update S&P Global Market Intelligence actions.</p>"""
    share_sand_pgmi_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share S&P Global Market Intelligence actions.</p>"""
    use_sand_pgmi_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use S&P Global Market Intelligence actions.</p>"""
    sand_p_global_energy_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using S&P Global Energy connectors.</p>"""
    create_and_update_sand_p_global_energy_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update S&P Global Energy actions.</p>"""
    share_sand_p_global_energy_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share S&P Global Energy actions.</p>"""
    use_sand_p_global_energy_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use S&P Global Energy actions.</p>"""
    bamboo_hr_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using BambooHR connectors.</p>"""
    create_and_update_bamboo_hr_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update BambooHR actions.</p>"""
    share_bamboo_hr_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share BambooHR actions.</p>"""
    use_bamboo_hr_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use BambooHR actions.</p>"""
    box_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Box Agent connectors.</p>"""
    create_and_update_box_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Box Agent actions.</p>"""
    share_box_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Box Agent actions.</p>"""
    use_box_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Box Agent actions.</p>"""
    canva_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Canva Agent connectors.</p>"""
    create_and_update_canva_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Canva Agent actions.</p>"""
    share_canva_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Canva Agent actions.</p>"""
    use_canva_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Canva Agent actions.</p>"""
    github_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using GitHub connectors.</p>"""
    create_and_update_github_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update GitHub actions.</p>"""
    share_github_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share GitHub actions.</p>"""
    use_github_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use GitHub actions.</p>"""
    notion_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Notion connectors.</p>"""
    create_and_update_notion_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Notion actions.</p>"""
    share_notion_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Notion actions.</p>"""
    use_notion_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Notion actions.</p>"""
    linear_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Linear connectors.</p>"""
    create_and_update_linear_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Linear actions.</p>"""
    share_linear_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Linear actions.</p>"""
    use_linear_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Linear actions.</p>"""
    hugging_face_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using HuggingFace connectors.</p>"""
    create_and_update_hugging_face_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update HuggingFace actions.</p>"""
    share_hugging_face_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share HuggingFace actions.</p>"""
    use_hugging_face_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use HuggingFace actions.</p>"""
    monday_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Monday connectors.</p>"""
    create_and_update_monday_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Monday actions.</p>"""
    share_monday_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Monday actions.</p>"""
    use_monday_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Monday actions.</p>"""
    hubspot_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Hubspot connectors.</p>"""
    create_and_update_hubspot_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Hubspot actions.</p>"""
    share_hubspot_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Hubspot actions.</p>"""
    use_hubspot_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Hubspot actions.</p>"""
    intercom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Intercom connectors.</p>"""
    create_and_update_intercom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Intercom actions.</p>"""
    share_intercom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Intercom actions.</p>"""
    use_intercom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Intercom actions.</p>"""
    new_relic_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using New Relic connectors.</p>"""
    create_and_update_new_relic_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update New Relic actions.</p>"""
    share_new_relic_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share New Relic actions.</p>"""
    use_new_relic_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use New Relic actions.</p>"""
    pager_duty_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using PagerDuty Agent connectors.</p>"""
    create_and_update_pager_duty_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update PagerDuty Agent actions.</p>"""
    share_pager_duty_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share PagerDuty Agent actions.</p>"""
    use_pager_duty_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use PagerDuty Agent actions.</p>"""
    visier_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Visier Agent connectors.</p>"""
    create_and_update_visier_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Visier Agent actions.</p>"""
    share_visier_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Visier Agent actions.</p>"""
    use_visier_agent_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Visier Agent actions.</p>"""
    zoom_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Zoom connectors.</p>"""
    create_and_update_zoom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Zoom actions.</p>"""
    share_zoom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Zoom actions.</p>"""
    use_zoom_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Zoom actions.</p>"""
    snow_flake_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Snowflake Cortex Agent connectors.</p>"""
    create_and_update_snow_flake_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Snowflake Cortex Agent actions.</p>"""
    share_snow_flake_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Snowflake Cortex Agent actions.</p>"""
    use_snow_flake_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Snowflake Cortex Agent actions.</p>"""
    zapier_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Zapier Agent connectors.</p>"""
    create_and_update_zapier_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Zapier Agent actions.</p>"""
    share_zapier_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Zapier Agent actions.</p>"""
    use_zapier_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Zapier Agent actions.</p>"""
    airtable_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Airtable connectors.</p>"""
    create_and_update_airtable_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Airtable actions.</p>"""
    share_airtable_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Airtable actions.</p>"""
    use_airtable_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Airtable actions.</p>"""
    dropbox_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Dropbox connectors.</p>"""
    create_and_update_dropbox_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Dropbox actions.</p>"""
    share_dropbox_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Dropbox actions.</p>"""
    use_dropbox_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Dropbox actions.</p>"""
    gmail_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Gmail connectors.</p>"""
    create_and_update_gmail_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Gmail actions.</p>"""
    share_gmail_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Gmail actions.</p>"""
    use_gmail_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Gmail actions.</p>"""
    google_analytics_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Analytics connectors.</p>"""
    create_and_update_google_analytics_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Analytics actions.</p>"""
    share_google_analytics_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Analytics actions.</p>"""
    use_google_analytics_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Analytics actions.</p>"""
    google_docs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Docs connectors.</p>"""
    create_and_update_google_docs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Docs actions.</p>"""
    share_google_docs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Docs actions.</p>"""
    use_google_docs_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Docs actions.</p>"""
    google_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Drive connectors.</p>"""
    create_and_update_google_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Drive actions.</p>"""
    share_google_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Drive actions.</p>"""
    use_google_drive_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Drive actions.</p>"""
    google_meet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Meet connectors.</p>"""
    create_and_update_google_meet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Meet actions.</p>"""
    share_google_meet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Meet actions.</p>"""
    use_google_meet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Meet actions.</p>"""
    google_sheets_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Sheets connectors.</p>"""
    create_and_update_google_sheets_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Sheets actions.</p>"""
    share_google_sheets_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Sheets actions.</p>"""
    use_google_sheets_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Sheets actions.</p>"""
    google_slides_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Slides connectors.</p>"""
    create_and_update_google_slides_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Slides actions.</p>"""
    share_google_slides_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Slides actions.</p>"""
    use_google_slides_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Slides actions.</p>"""
    quick_books_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using QuickBooks connectors.</p>"""
    create_and_update_quick_books_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update QuickBooks actions.</p>"""
    share_quick_books_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share QuickBooks actions.</p>"""
    use_quick_books_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use QuickBooks actions.</p>"""
    figma_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Figma connectors.</p>"""
    create_and_update_figma_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Figma actions.</p>"""
    share_figma_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Figma actions.</p>"""
    use_figma_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Figma actions.</p>"""
    whats_app_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using WhatsApp connectors.</p>"""
    create_and_update_whats_app_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update WhatsApp actions.</p>"""
    share_whats_app_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share WhatsApp actions.</p>"""
    use_whats_app_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use WhatsApp actions.</p>"""
    google_chat_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Google Chat connectors.</p>"""
    create_and_update_google_chat_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Google Chat actions.</p>"""
    share_google_chat_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Chat actions.</p>"""
    use_google_chat_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Google Chat actions.</p>"""
    one_note_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Microsoft OneNote connectors.</p>"""
    create_and_update_one_note_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Microsoft OneNote actions.</p>"""
    share_one_note_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Microsoft OneNote actions.</p>"""
    use_one_note_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Microsoft OneNote actions.</p>"""
    shopify_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Shopify connectors.</p>"""
    create_and_update_shopify_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Shopify actions.</p>"""
    share_shopify_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Shopify actions.</p>"""
    use_shopify_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Shopify actions.</p>"""
    adobe_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Adobe Marketing Agent connectors.</p>"""
    create_and_update_adobe_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Adobe Marketing Agent actions.</p>"""
    share_adobe_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Adobe Marketing Agent actions.</p>"""
    use_adobe_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Adobe Marketing Agent actions.</p>"""
    cisco_webex_vidcast_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Cisco Webex Video Messaging Agent connectors.</p>"""
    create_and_update_cisco_webex_vidcast_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Cisco Webex Video Messaging Agent actions.</p>"""
    share_cisco_webex_vidcast_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Cisco Webex Video Messaging Agent actions.</p>"""
    use_cisco_webex_vidcast_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Cisco Webex Video Messaging Agent actions.</p>"""
    cisco_webex_meetings_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Cisco Webex Meetings connectors.</p>"""
    create_and_update_cisco_webex_meetings_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Cisco Webex Meetings actions.</p>"""
    share_cisco_webex_meetings_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Cisco Webex Meetings actions.</p>"""
    use_cisco_webex_meetings_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Cisco Webex Meetings actions.</p>"""
    dun_and_bradstreet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Dun and Bradstreet connectors.</p>"""
    create_and_update_dun_and_bradstreet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Dun and Bradstreet actions.</p>"""
    share_dun_and_bradstreet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Dun and Bradstreet actions.</p>"""
    use_dun_and_bradstreet_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Dun and Bradstreet actions.</p>"""
    hg_insights_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using HG Insights Agent connectors.</p>"""
    create_and_update_hg_insights_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update HG Insights Agent actions.</p>"""
    share_hg_insights_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share HG Insights Agent actions.</p>"""
    use_hg_insights_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use HG Insights Agent actions.</p>"""
    zoom_info_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using ZoomInfo Agent connectors.</p>"""
    create_and_update_zoom_info_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update ZoomInfo Agent actions.</p>"""
    share_zoom_info_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share ZoomInfo Agent actions.</p>"""
    use_zoom_info_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use ZoomInfo Agent actions.</p>"""
    moodys_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Moody's GenAI Ready Data connectors.</p>"""
    create_and_update_moodys_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Moody's GenAI Ready Data actions.</p>"""
    share_moodys_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Moody's GenAI Ready Data actions.</p>"""
    use_moodys_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Moody's GenAI Ready Data actions.</p>"""
    bee_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Bee connectors.</p>"""
    create_and_update_bee_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Bee actions.</p>"""
    share_bee_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Bee actions.</p>"""
    use_bee_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Bee actions.</p>"""
    gong_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Gong connectors.</p>"""
    create_and_update_gong_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Gong actions.</p>"""
    share_gong_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Gong actions.</p>"""
    use_gong_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Gong actions.</p>"""
    amplitude_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Amplitude connectors.</p>"""
    create_and_update_amplitude_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Amplitude actions.</p>"""
    share_amplitude_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amplitude actions.</p>"""
    use_amplitude_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amplitude actions.</p>"""
    amazon_selling_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Amazon Selling Partner connectors.</p>"""
    create_and_update_amazon_selling_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Amazon Selling Partner actions.</p>"""
    share_amazon_selling_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon Selling Partner actions.</p>"""
    use_amazon_selling_partner_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon Selling Partner actions.</p>"""
    docusign_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Docusign connectors.</p>"""
    create_and_update_docusign_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Docusign actions.</p>"""
    share_docusign_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Docusign actions.</p>"""
    use_docusign_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Docusign actions.</p>"""
    epiq_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Epiq AI connectors.</p>"""
    create_and_update_epiq_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Epiq AI actions.</p>"""
    share_epiq_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Epiq AI actions.</p>"""
    use_epiq_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Epiq AI actions.</p>"""
    informatica_catalog_discovery_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Informatica Catalog Discovery connectors.</p>"""
    create_and_update_informatica_catalog_discovery_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Informatica Catalog Discovery actions.</p>"""
    share_informatica_catalog_discovery_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Informatica Catalog Discovery actions.</p>"""
    use_informatica_catalog_discovery_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Informatica Catalog Discovery actions.</p>"""
    informatica_data_explorer_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Informatica Data Exploration Agent connectors.</p>"""
    create_and_update_informatica_data_explorer_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Informatica Data Exploration Agent actions.</p>"""
    share_informatica_data_explorer_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Informatica Data Exploration Agent actions.</p>"""
    use_informatica_data_explorer_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Informatica Data Exploration Agent actions.</p>"""
    net_documents_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using NetDocuments connectors.</p>"""
    create_and_update_net_documents_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update NetDocuments actions.</p>"""
    share_net_documents_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share NetDocuments actions.</p>"""
    use_net_documents_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use NetDocuments actions.</p>"""
    verisk_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Verisk Underwriting Intelligence connectors.</p>"""
    create_and_update_verisk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Verisk Underwriting Intelligence actions.</p>"""
    share_verisk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Verisk Underwriting Intelligence actions.</p>"""
    use_verisk_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Verisk Underwriting Intelligence actions.</p>"""
    harvey_legal_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Harvey Legal AI connectors.</p>"""
    create_and_update_harvey_legal_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Harvey Legal AI actions.</p>"""
    share_harvey_legal_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Harvey Legal AI actions.</p>"""
    use_harvey_legal_ai_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Harvey Legal AI actions.</p>"""
    aws_events_central_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using AWS Events Central connectors.</p>"""
    create_and_update_aws_events_central_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update AWS Events Central actions.</p>"""
    share_aws_events_central_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share AWS Events Central actions.</p>"""
    use_aws_events_central_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use AWS Events Central actions.</p>"""
    tableau_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Tableau connectors.</p>"""
    create_and_update_tableau_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Tableau actions.</p>"""
    share_tableau_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Tableau actions.</p>"""
    use_tableau_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Tableau actions.</p>"""
    clio_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Clio connectors.</p>"""
    create_and_update_clio_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Clio actions.</p>"""
    share_clio_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Clio actions.</p>"""
    use_clio_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Clio actions.</p>"""
    legora_action: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform actions using Legora connectors.</p>"""
    create_and_update_legora_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Legora actions.</p>"""
    share_legora_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Legora actions.</p>"""
    use_legora_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Legora actions.</p>"""
    meta_ads_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to perform actions using Meta Ads connectors.</p>"""
    create_and_update_meta_ads_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update Meta Ads actions.</p>"""
    share_meta_ads_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Meta Ads actions.</p>"""
    use_meta_ads_action: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Meta Ads actions.</p>"""
    topic: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform Topic-related actions.</p>"""
    edit_visual_with_q: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to Edit Visual with AI</p>"""
    build_calculated_field_with_q: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to Build Calculation with AI</p>"""
    create_dashboard_executive_summary_with_q: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to Create Executive Summary</p>"""
    space: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform space-related actions.</p>"""
    create_spaces: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to create spaces.</p>"""
    share_spaces: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to share spaces with other users and groups.</p>"""
    chat_agent: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform chat-related actions.</p>"""
    create_chat_agents: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create chat agents.</p>"""
    share_chat_agents: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share chat agents with other users and groups.</p>"""
    research: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform research-related actions.</p>"""
    self_upgrade_user_role: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to enable users to upgrade their user role.</p>"""
    extension: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform Extension-related actions.</p>"""
    use_browser_extension: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon Quick through the browser extension for Chrome, Firefox, and Edge.</p>"""
    use_word_add_in_extension: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon Quick through the Microsoft Word add-in.</p>"""
    use_outlook_add_in_extension: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon Quick through the Microsoft Outlook add-in.</p>"""
    use_excel_add_in_extension: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon Quick through the Microsoft Excel add-in.</p>"""
    use_powerpoint_add_in_extension: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use Amazon Quick through the Microsoft PowerPoint add-in.</p>"""
    manage_shared_folders: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, delete and view shared folders (both restricted and unrestricted), ability to add any asset to shared folders, and ability to share the folders.</p> <p> <b>Note:</b> This does <i>not</i> prevent inheriting access to assets that others share with them through folder membership.</p>"""
    generate_analyses: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to generate analysis using AI</p>"""
    story: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform Story-related actions.</p>"""
    scenario: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to perform Scenario-related actions.</p>"""
    trigger: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to manage trigger-related settings for flows and automations.</p>"""
    schedule_trigger: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, view, edit, delete, and run schedule triggers for flows and automations.</p>"""
    inbound_email_trigger: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, view, edit, delete, and run inbound email triggers for flows and automations.</p>"""
    quick_event_trigger: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, view, edit, delete, and run Quick event triggers for flows and automations.</p>"""
    file_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share file data sources.</p>"""
    create_file_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create file data sources.</p>"""
    update_file_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update file data sources.</p>"""
    share_file_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share file data sources.</p>"""
    s3_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon S3 data sources.</p>"""
    create_s3_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon S3 data sources.</p>"""
    update_s3_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon S3 data sources.</p>"""
    share_s3_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon S3 data sources.</p>"""
    s3_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon S3 Analytics data sources.</p>"""
    create_s3_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon S3 Analytics data sources.</p>"""
    update_s3_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon S3 Analytics data sources.</p>"""
    share_s3_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon S3 Analytics data sources.</p>"""
    s3_tables_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon S3 Tables data sources.</p>"""
    create_s3_tables_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon S3 Tables data sources.</p>"""
    update_s3_tables_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon S3 Tables data sources.</p>"""
    share_s3_tables_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon S3 Tables data sources.</p>"""
    athena_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon Athena data sources.</p>"""
    create_athena_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon Athena data sources.</p>"""
    update_athena_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon Athena data sources.</p>"""
    share_athena_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon Athena data sources.</p>"""
    rds_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share auto-discovered Amazon RDS data sources.</p>"""
    create_rds_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create auto-discovered Amazon RDS data sources.</p>"""
    update_rds_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update auto-discovered Amazon RDS data sources.</p>"""
    share_rds_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share auto-discovered Amazon RDS data sources.</p>"""
    redshift_auto_discovered_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share auto-discovered Amazon Redshift data sources.</p>"""
    create_redshift_auto_discovered_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create auto-discovered Amazon Redshift data sources.</p>"""
    update_redshift_auto_discovered_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update auto-discovered Amazon Redshift data sources.</p>"""
    share_redshift_auto_discovered_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share auto-discovered Amazon Redshift data sources.</p>"""
    redshift_manual_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share manually configured Amazon Redshift data sources.</p>"""
    create_redshift_manual_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create manually configured Amazon Redshift data sources.</p>"""
    update_redshift_manual_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update manually configured Amazon Redshift data sources.</p>"""
    share_redshift_manual_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share manually configured Amazon Redshift data sources.</p>"""
    open_search_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon OpenSearch Service data sources.</p>"""
    create_open_search_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon OpenSearch Service data sources.</p>"""
    update_open_search_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon OpenSearch Service data sources.</p>"""
    share_open_search_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon OpenSearch Service data sources.</p>"""
    timestream_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon Timestream data sources.</p>"""
    create_timestream_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon Timestream data sources.</p>"""
    update_timestream_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon Timestream data sources.</p>"""
    share_timestream_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon Timestream data sources.</p>"""
    aurora_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon Aurora data sources.</p>"""
    create_aurora_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon Aurora data sources.</p>"""
    update_aurora_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon Aurora data sources.</p>"""
    share_aurora_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon Aurora data sources.</p>"""
    my_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share MySQL data sources.</p>"""
    create_my_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create MySQL data sources.</p>"""
    update_my_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update MySQL data sources.</p>"""
    share_my_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share MySQL data sources.</p>"""
    postgre_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share PostgreSQL data sources.</p>"""
    create_postgre_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create PostgreSQL data sources.</p>"""
    update_postgre_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update PostgreSQL data sources.</p>"""
    share_postgre_sql_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share PostgreSQL data sources.</p>"""
    oracle_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Oracle data sources.</p>"""
    create_oracle_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Oracle data sources.</p>"""
    update_oracle_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Oracle data sources.</p>"""
    share_oracle_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Oracle data sources.</p>"""
    sql_server_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share SQL Server data sources.</p>"""
    create_sql_server_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create SQL Server data sources.</p>"""
    update_sql_server_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update SQL Server data sources.</p>"""
    share_sql_server_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SQL Server data sources.</p>"""
    maria_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share MariaDB data sources.</p>"""
    create_maria_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create MariaDB data sources.</p>"""
    update_maria_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update MariaDB data sources.</p>"""
    share_maria_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share MariaDB data sources.</p>"""
    snowflake_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Snowflake data sources.</p>"""
    create_snowflake_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Snowflake data sources.</p>"""
    update_snowflake_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Snowflake data sources.</p>"""
    share_snowflake_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Snowflake data sources.</p>"""
    google_big_query_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Google BigQuery data sources.</p>"""
    create_google_big_query_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Google BigQuery data sources.</p>"""
    update_google_big_query_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Google BigQuery data sources.</p>"""
    share_google_big_query_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google BigQuery data sources.</p>"""
    databricks_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Databricks data sources.</p>"""
    create_databricks_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Databricks data sources.</p>"""
    update_databricks_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Databricks data sources.</p>"""
    share_databricks_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Databricks data sources.</p>"""
    starburst_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Starburst data sources.</p>"""
    create_starburst_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Starburst data sources.</p>"""
    update_starburst_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Starburst data sources.</p>"""
    share_starburst_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Starburst data sources.</p>"""
    trino_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Trino data sources.</p>"""
    create_trino_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Trino data sources.</p>"""
    update_trino_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Trino data sources.</p>"""
    share_trino_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Trino data sources.</p>"""
    impala_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Impala data sources.</p>"""
    create_impala_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Impala data sources.</p>"""
    update_impala_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Impala data sources.</p>"""
    share_impala_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Impala data sources.</p>"""
    teradata_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Teradata data sources.</p>"""
    create_teradata_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Teradata data sources.</p>"""
    update_teradata_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Teradata data sources.</p>"""
    share_teradata_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Teradata data sources.</p>"""
    presto_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Presto data sources.</p>"""
    create_presto_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Presto data sources.</p>"""
    update_presto_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Presto data sources.</p>"""
    share_presto_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Presto data sources.</p>"""
    spark_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Spark data sources.</p>"""
    create_spark_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Spark data sources.</p>"""
    update_spark_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Spark data sources.</p>"""
    share_spark_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Spark data sources.</p>"""
    exasol_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Exasol data sources.</p>"""
    create_exasol_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Exasol data sources.</p>"""
    update_exasol_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Exasol data sources.</p>"""
    share_exasol_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Exasol data sources.</p>"""
    db2_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Db2 data sources.</p>"""
    create_db2_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Db2 data sources.</p>"""
    update_db2_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Db2 data sources.</p>"""
    share_db2_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Db2 data sources.</p>"""
    sap_hana_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share SAP HANA data sources.</p>"""
    create_sap_hana_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create SAP HANA data sources.</p>"""
    update_sap_hana_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update SAP HANA data sources.</p>"""
    share_sap_hana_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share SAP HANA data sources.</p>"""
    denodo_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Denodo data sources.</p>"""
    create_denodo_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Denodo data sources.</p>"""
    update_denodo_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Denodo data sources.</p>"""
    share_denodo_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Denodo data sources.</p>"""
    dremio_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Dremio data sources.</p>"""
    create_dremio_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Dremio data sources.</p>"""
    update_dremio_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Dremio data sources.</p>"""
    share_dremio_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Dremio data sources.</p>"""
    salesforce_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Salesforce data sources.</p>"""
    create_salesforce_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Salesforce data sources.</p>"""
    update_salesforce_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Salesforce data sources.</p>"""
    share_salesforce_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Salesforce data sources.</p>"""
    radiant_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon QuickSight data sources.</p>"""
    create_radiant_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon QuickSight data sources.</p>"""
    update_radiant_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon QuickSight data sources.</p>"""
    share_radiant_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon QuickSight data sources.</p>"""
    pay_pal_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share PayPal data sources.</p>"""
    create_pay_pal_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create PayPal data sources.</p>"""
    update_pay_pal_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update PayPal data sources.</p>"""
    share_pay_pal_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share PayPal data sources.</p>"""
    square_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Square data sources.</p>"""
    create_square_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Square data sources.</p>"""
    update_square_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Square data sources.</p>"""
    share_square_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Square data sources.</p>"""
    git_hub_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share GitHub data sources.</p>"""
    create_git_hub_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create GitHub data sources.</p>"""
    update_git_hub_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update GitHub data sources.</p>"""
    share_git_hub_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share GitHub data sources.</p>"""
    twitter_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Twitter data sources.</p>"""
    create_twitter_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Twitter data sources.</p>"""
    update_twitter_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Twitter data sources.</p>"""
    share_twitter_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Twitter data sources.</p>"""
    jira_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Jira data sources.</p>"""
    create_jira_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Jira data sources.</p>"""
    update_jira_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Jira data sources.</p>"""
    share_jira_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Jira data sources.</p>"""
    service_now_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share ServiceNow data sources.</p>"""
    create_service_now_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create ServiceNow data sources.</p>"""
    update_service_now_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update ServiceNow data sources.</p>"""
    share_service_now_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share ServiceNow data sources.</p>"""
    adobe_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Adobe Analytics data sources.</p>"""
    create_adobe_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Adobe Analytics data sources.</p>"""
    update_adobe_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Adobe Analytics data sources.</p>"""
    share_adobe_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Adobe Analytics data sources.</p>"""
    google_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Google Analytics data sources.</p>"""
    create_google_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Google Analytics data sources.</p>"""
    update_google_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Google Analytics data sources.</p>"""
    share_google_analytics_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Analytics data sources.</p>"""
    google_sheets_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Google Sheets data sources.</p>"""
    create_google_sheets_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Google Sheets data sources.</p>"""
    update_google_sheets_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Google Sheets data sources.</p>"""
    share_google_sheets_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Google Sheets data sources.</p>"""
    document_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon DocumentDB data sources.</p>"""
    create_document_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon DocumentDB data sources.</p>"""
    update_document_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon DocumentDB data sources.</p>"""
    share_document_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon DocumentDB data sources.</p>"""
    mongo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share MongoDB data sources.</p>"""
    create_mongo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create MongoDB data sources.</p>"""
    update_mongo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update MongoDB data sources.</p>"""
    share_mongo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share MongoDB data sources.</p>"""
    mongo_atlas_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share MongoDB Atlas data sources.</p>"""
    create_mongo_atlas_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create MongoDB Atlas data sources.</p>"""
    update_mongo_atlas_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update MongoDB Atlas data sources.</p>"""
    share_mongo_atlas_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share MongoDB Atlas data sources.</p>"""
    dynamo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create, update, and share Amazon DynamoDB data sources.</p>"""
    create_dynamo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create Amazon DynamoDB data sources.</p>"""
    update_dynamo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to update Amazon DynamoDB data sources.</p>"""
    share_dynamo_db_data_source: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share Amazon DynamoDB data sources.</p>"""
    remote_managed_browser_automation: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to automate remote managed browser actions.</p>"""
    browser_automation: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to automate browser actions.</p>"""
    engram_builder: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to build and manage engrams.</p>"""
    knowledge_memory: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and access knowledge memory.</p>"""
    create_and_update_brand_kit: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to create and update brand kits.</p>"""
    code_execution: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to execute code locally.</p>"""
    share_flows: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to share flows.</p>"""
    share_flows_with_namespace: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share flows with all users in the namespace.</p>"""
    image_generation: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to generate images.</p>"""
    task_management: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to manage tasks.</p>"""
    quick_desktop: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to use desktop features.</p>"""
    chat_notifications: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to receive chat notifications.</p>"""
    skill: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to use skills.</p>"""
    share_skill: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to share skills.</p>"""
    share_skill_with_namespace: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to share skills with all users in the namespace.</p>"""
    plugin: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to use plugins.</p>"""
    share_plugin: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to share plugins.</p>"""
    use_smart_approvals: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use smart approvals.</p>"""
    use_voice_mode: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to use voice mode.</p>"""
    manage_triggers: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to manage triggers.</p>"""
    briefing: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to use briefings.</p>"""
    acp_agents: NotRequired["capo_quicksight.types.capability_state.CapabilityState"]
    """<p>The ability to use coding agents.</p>"""
    set_skill_default_install: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to publish skills that are installed by default for other users.</p>"""
    set_skill_default_install_for_namespace: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to publish skills that are installed by default for all users in the namespace.</p>"""
    set_chat_agent_default_install: NotRequired[
        "capo_quicksight.types.capability_state.CapabilityState"
    ]
    """<p>The ability to publish chat agents that are installed by default for other users.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Capabilities) -> dict:
    out: dict = {}
    if "export_to_csv" in value:
        import capo_quicksight.types.capability_state

        out["ExportToCsv"] = capo_quicksight.types.capability_state._serialize_json(
            value["export_to_csv"]
        )
    if "export_to_excel" in value:
        import capo_quicksight.types.capability_state

        out["ExportToExcel"] = capo_quicksight.types.capability_state._serialize_json(
            value["export_to_excel"]
        )
    if "export_to_pdf" in value:
        import capo_quicksight.types.capability_state

        out["ExportToPdf"] = capo_quicksight.types.capability_state._serialize_json(
            value["export_to_pdf"]
        )
    if "print_reports" in value:
        import capo_quicksight.types.capability_state

        out["PrintReports"] = capo_quicksight.types.capability_state._serialize_json(
            value["print_reports"]
        )
    if "create_and_update_themes" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateThemes"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_themes"]
            )
        )
    if "add_or_run_anomaly_detection_for_analyses" in value:
        import capo_quicksight.types.capability_state

        out["AddOrRunAnomalyDetectionForAnalyses"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["add_or_run_anomaly_detection_for_analyses"]
            )
        )
    if "share_analyses" in value:
        import capo_quicksight.types.capability_state

        out["ShareAnalyses"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_analyses"]
        )
    if "create_and_update_datasets" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateDatasets"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_datasets"]
            )
        )
    if "share_datasets" in value:
        import capo_quicksight.types.capability_state

        out["ShareDatasets"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_datasets"]
        )
    if "subscribe_dashboard_email_reports" in value:
        import capo_quicksight.types.capability_state

        out["SubscribeDashboardEmailReports"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["subscribe_dashboard_email_reports"]
            )
        )
    if "create_and_update_dashboard_email_reports" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateDashboardEmailReports"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_dashboard_email_reports"]
            )
        )
    if "share_dashboards" in value:
        import capo_quicksight.types.capability_state

        out["ShareDashboards"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_dashboards"]
        )
    if "create_and_update_threshold_alerts" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateThresholdAlerts"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_threshold_alerts"]
            )
        )
    if "rename_shared_folders" in value:
        import capo_quicksight.types.capability_state

        out["RenameSharedFolders"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["rename_shared_folders"]
            )
        )
    if "create_shared_folders" in value:
        import capo_quicksight.types.capability_state

        out["CreateSharedFolders"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_shared_folders"]
            )
        )
    if "create_and_update_data_sources" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateDataSources"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_data_sources"]
            )
        )
    if "share_data_sources" in value:
        import capo_quicksight.types.capability_state

        out["ShareDataSources"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_data_sources"]
            )
        )
    if "view_account_spice_capacity" in value:
        import capo_quicksight.types.capability_state

        out["ViewAccountSPICECapacity"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["view_account_spice_capacity"]
            )
        )
    if "create_spice_dataset" in value:
        import capo_quicksight.types.capability_state

        out["CreateSPICEDataset"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_spice_dataset"]
            )
        )
    if "export_to_pdf_in_scheduled_reports" in value:
        import capo_quicksight.types.capability_state

        out["ExportToPdfInScheduledReports"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["export_to_pdf_in_scheduled_reports"]
            )
        )
    if "export_to_csv_in_scheduled_reports" in value:
        import capo_quicksight.types.capability_state

        out["ExportToCsvInScheduledReports"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["export_to_csv_in_scheduled_reports"]
            )
        )
    if "export_to_excel_in_scheduled_reports" in value:
        import capo_quicksight.types.capability_state

        out["ExportToExcelInScheduledReports"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["export_to_excel_in_scheduled_reports"]
            )
        )
    if "include_content_in_scheduled_reports_email" in value:
        import capo_quicksight.types.capability_state

        out["IncludeContentInScheduledReportsEmail"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["include_content_in_scheduled_reports_email"]
            )
        )
    if "dashboard" in value:
        import capo_quicksight.types.capability_state

        out["Dashboard"] = capo_quicksight.types.capability_state._serialize_json(
            value["dashboard"]
        )
    if "analysis" in value:
        import capo_quicksight.types.capability_state

        out["Analysis"] = capo_quicksight.types.capability_state._serialize_json(
            value["analysis"]
        )
    if "automate" in value:
        import capo_quicksight.types.capability_state

        out["Automate"] = capo_quicksight.types.capability_state._serialize_json(
            value["automate"]
        )
    if "flow" in value:
        import capo_quicksight.types.capability_state

        out["Flow"] = capo_quicksight.types.capability_state._serialize_json(
            value["flow"]
        )
    if "apps" in value:
        import capo_quicksight.types.capability_state

        out["Apps"] = capo_quicksight.types.capability_state._serialize_json(
            value["apps"]
        )
    if "create_and_update_apps" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateApps"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_apps"]
            )
        )
    if "share_apps" in value:
        import capo_quicksight.types.capability_state

        out["ShareApps"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_apps"]
        )
    if "invoke_apps_ai_inference" in value:
        import capo_quicksight.types.capability_state

        out["InvokeAppsAIInference"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["invoke_apps_ai_inference"]
            )
        )
    if "access_apps_native_data_store" in value:
        import capo_quicksight.types.capability_state

        out["AccessAppsNativeDataStore"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["access_apps_native_data_store"]
            )
        )
    if "publish_without_approval" in value:
        import capo_quicksight.types.capability_state

        out["PublishWithoutApproval"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["publish_without_approval"]
            )
        )
    if "use_bedrock_models" in value:
        import capo_quicksight.types.capability_state

        out["UseBedrockModels"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_bedrock_models"]
            )
        )
    if "perform_flow_ui_task" in value:
        import capo_quicksight.types.capability_state

        out["PerformFlowUiTask"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["perform_flow_ui_task"]
            )
        )
    if "approve_flow_share_requests" in value:
        import capo_quicksight.types.capability_state

        out["ApproveFlowShareRequests"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["approve_flow_share_requests"]
            )
        )
    if "use_agent_web_search" in value:
        import capo_quicksight.types.capability_state

        out["UseAgentWebSearch"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_agent_web_search"]
            )
        )
    if "knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["KnowledgeBase"] = capo_quicksight.types.capability_state._serialize_json(
            value["knowledge_base"]
        )
    if "create_and_update_knowledge_bases" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateKnowledgeBases"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_knowledge_bases"]
            )
        )
    if "share_knowledge_bases" in value:
        import capo_quicksight.types.capability_state

        out["ShareKnowledgeBases"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_knowledge_bases"]
            )
        )
    if "share_point_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["SharePointKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_point_knowledge_base"]
            )
        )
    if "create_and_update_share_point_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSharePointKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_share_point_knowledge_base"]
            )
        )
    if "share_share_point_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareSharePointKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_share_point_knowledge_base"]
            )
        )
    if "use_share_point_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseSharePointKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_share_point_knowledge_base"]
            )
        )
    if "google_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["GoogleDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_drive_knowledge_base"]
            )
        )
    if "create_and_update_google_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_drive_knowledge_base"]
            )
        )
    if "share_google_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_drive_knowledge_base"]
            )
        )
    if "use_google_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_drive_knowledge_base"]
            )
        )
    if "web_crawler_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["WebCrawlerKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["web_crawler_knowledge_base"]
            )
        )
    if "create_and_update_web_crawler_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateWebCrawlerKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_web_crawler_knowledge_base"]
            )
        )
    if "share_web_crawler_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareWebCrawlerKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_web_crawler_knowledge_base"]
            )
        )
    if "use_web_crawler_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseWebCrawlerKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_web_crawler_knowledge_base"]
            )
        )
    if "s3_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["S3KnowledgeBase"] = capo_quicksight.types.capability_state._serialize_json(
            value["s3_knowledge_base"]
        )
    if "create_and_update_s3_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateS3KnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_s3_knowledge_base"]
            )
        )
    if "share_s3_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareS3KnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_s3_knowledge_base"]
            )
        )
    if "use_s3_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseS3KnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_s3_knowledge_base"]
            )
        )
    if "confluence_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ConfluenceKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["confluence_knowledge_base"]
            )
        )
    if "create_and_update_confluence_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateConfluenceKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_confluence_knowledge_base"]
            )
        )
    if "share_confluence_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareConfluenceKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_confluence_knowledge_base"]
            )
        )
    if "use_confluence_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseConfluenceKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_confluence_knowledge_base"]
            )
        )
    if "one_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["OneDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["one_drive_knowledge_base"]
            )
        )
    if "create_and_update_one_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateOneDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_one_drive_knowledge_base"]
            )
        )
    if "share_one_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareOneDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_one_drive_knowledge_base"]
            )
        )
    if "use_one_drive_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseOneDriveKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_one_drive_knowledge_base"]
            )
        )
    if "q_business_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["QBusinessKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["q_business_knowledge_base"]
            )
        )
    if "create_and_update_q_business_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateQBusinessKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_q_business_knowledge_base"]
            )
        )
    if "share_q_business_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareQBusinessKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_q_business_knowledge_base"]
            )
        )
    if "use_q_business_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseQBusinessKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_q_business_knowledge_base"]
            )
        )
    if "bedrock_managed_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["BedrockManagedKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["bedrock_managed_knowledge_base"]
            )
        )
    if "create_and_update_bedrock_managed_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateBedrockManagedKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_bedrock_managed_knowledge_base"]
            )
        )
    if "share_bedrock_managed_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareBedrockManagedKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_bedrock_managed_knowledge_base"]
            )
        )
    if "use_bedrock_managed_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseBedrockManagedKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_bedrock_managed_knowledge_base"]
            )
        )
    if "box_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["BoxKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["box_knowledge_base"]
            )
        )
    if "create_and_update_box_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateBoxKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_box_knowledge_base"]
            )
        )
    if "share_box_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareBoxKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_box_knowledge_base"]
            )
        )
    if "use_box_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseBoxKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_box_knowledge_base"]
            )
        )
    if "idc_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["IDCKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["idc_knowledge_base"]
            )
        )
    if "create_and_update_idc_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateIDCKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_idc_knowledge_base"]
            )
        )
    if "share_idc_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["ShareIDCKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_idc_knowledge_base"]
            )
        )
    if "use_idc_knowledge_base" in value:
        import capo_quicksight.types.capability_state

        out["UseIDCKnowledgeBase"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_idc_knowledge_base"]
            )
        )
    if "action" in value:
        import capo_quicksight.types.capability_state

        out["Action"] = capo_quicksight.types.capability_state._serialize_json(
            value["action"]
        )
    if "generic_http_action" in value:
        import capo_quicksight.types.capability_state

        out["GenericHTTPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["generic_http_action"]
            )
        )
    if "create_and_update_generic_http_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGenericHTTPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_generic_http_action"]
            )
        )
    if "share_generic_http_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGenericHTTPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_generic_http_action"]
            )
        )
    if "use_generic_http_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGenericHTTPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_generic_http_action"]
            )
        )
    if "asana_action" in value:
        import capo_quicksight.types.capability_state

        out["AsanaAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["asana_action"]
        )
    if "create_and_update_asana_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAsanaAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_asana_action"]
            )
        )
    if "share_asana_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAsanaAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_asana_action"]
            )
        )
    if "use_asana_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAsanaAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_asana_action"]
        )
    if "slack_action" in value:
        import capo_quicksight.types.capability_state

        out["SlackAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["slack_action"]
        )
    if "create_and_update_slack_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSlackAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_slack_action"]
            )
        )
    if "share_slack_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSlackAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_slack_action"]
            )
        )
    if "use_slack_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSlackAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_slack_action"]
        )
    if "service_now_action" in value:
        import capo_quicksight.types.capability_state

        out["ServiceNowAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["service_now_action"]
            )
        )
    if "create_and_update_service_now_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateServiceNowAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_service_now_action"]
            )
        )
    if "share_service_now_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareServiceNowAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_service_now_action"]
            )
        )
    if "use_service_now_action" in value:
        import capo_quicksight.types.capability_state

        out["UseServiceNowAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_service_now_action"]
            )
        )
    if "salesforce_action" in value:
        import capo_quicksight.types.capability_state

        out["SalesforceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["salesforce_action"]
            )
        )
    if "create_and_update_salesforce_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSalesforceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_salesforce_action"]
            )
        )
    if "share_salesforce_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSalesforceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_salesforce_action"]
            )
        )
    if "use_salesforce_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSalesforceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_salesforce_action"]
            )
        )
    if "ms_exchange_action" in value:
        import capo_quicksight.types.capability_state

        out["MSExchangeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["ms_exchange_action"]
            )
        )
    if "create_and_update_ms_exchange_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateMSExchangeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_ms_exchange_action"]
            )
        )
    if "share_ms_exchange_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareMSExchangeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_ms_exchange_action"]
            )
        )
    if "use_ms_exchange_action" in value:
        import capo_quicksight.types.capability_state

        out["UseMSExchangeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_ms_exchange_action"]
            )
        )
    if "pager_duty_action" in value:
        import capo_quicksight.types.capability_state

        out["PagerDutyAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["pager_duty_action"]
        )
    if "create_and_update_pager_duty_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdatePagerDutyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_pager_duty_action"]
            )
        )
    if "share_pager_duty_action" in value:
        import capo_quicksight.types.capability_state

        out["SharePagerDutyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_pager_duty_action"]
            )
        )
    if "use_pager_duty_action" in value:
        import capo_quicksight.types.capability_state

        out["UsePagerDutyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_pager_duty_action"]
            )
        )
    if "jira_action" in value:
        import capo_quicksight.types.capability_state

        out["JiraAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["jira_action"]
        )
    if "create_and_update_jira_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateJiraAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_jira_action"]
            )
        )
    if "share_jira_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareJiraAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_jira_action"]
        )
    if "use_jira_action" in value:
        import capo_quicksight.types.capability_state

        out["UseJiraAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_jira_action"]
        )
    if "confluence_action" in value:
        import capo_quicksight.types.capability_state

        out["ConfluenceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["confluence_action"]
            )
        )
    if "create_and_update_confluence_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateConfluenceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_confluence_action"]
            )
        )
    if "share_confluence_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareConfluenceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_confluence_action"]
            )
        )
    if "use_confluence_action" in value:
        import capo_quicksight.types.capability_state

        out["UseConfluenceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_confluence_action"]
            )
        )
    if "one_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["OneDriveAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["one_drive_action"]
        )
    if "create_and_update_one_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateOneDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_one_drive_action"]
            )
        )
    if "share_one_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareOneDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_one_drive_action"]
            )
        )
    if "use_one_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["UseOneDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_one_drive_action"]
            )
        )
    if "share_point_action" in value:
        import capo_quicksight.types.capability_state

        out["SharePointAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_point_action"]
            )
        )
    if "create_and_update_share_point_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSharePointAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_share_point_action"]
            )
        )
    if "share_share_point_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSharePointAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_share_point_action"]
            )
        )
    if "use_share_point_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSharePointAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_share_point_action"]
            )
        )
    if "ms_teams_action" in value:
        import capo_quicksight.types.capability_state

        out["MSTeamsAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["ms_teams_action"]
        )
    if "create_and_update_ms_teams_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateMSTeamsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_ms_teams_action"]
            )
        )
    if "share_ms_teams_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareMSTeamsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_ms_teams_action"]
            )
        )
    if "use_ms_teams_action" in value:
        import capo_quicksight.types.capability_state

        out["UseMSTeamsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_ms_teams_action"]
            )
        )
    if "google_calendar_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleCalendarAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_calendar_action"]
            )
        )
    if "create_and_update_google_calendar_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleCalendarAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_calendar_action"]
            )
        )
    if "share_google_calendar_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleCalendarAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_calendar_action"]
            )
        )
    if "use_google_calendar_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleCalendarAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_calendar_action"]
            )
        )
    if "zendesk_action" in value:
        import capo_quicksight.types.capability_state

        out["ZendeskAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["zendesk_action"]
        )
    if "create_and_update_zendesk_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateZendeskAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_zendesk_action"]
            )
        )
    if "share_zendesk_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareZendeskAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_zendesk_action"]
            )
        )
    if "use_zendesk_action" in value:
        import capo_quicksight.types.capability_state

        out["UseZendeskAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_zendesk_action"]
            )
        )
    if "smartsheet_action" in value:
        import capo_quicksight.types.capability_state

        out["SmartsheetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["smartsheet_action"]
            )
        )
    if "create_and_update_smartsheet_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSmartsheetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_smartsheet_action"]
            )
        )
    if "share_smartsheet_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSmartsheetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_smartsheet_action"]
            )
        )
    if "use_smartsheet_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSmartsheetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_smartsheet_action"]
            )
        )
    if "sap_business_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["SAPBusinessPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sap_business_partner_action"]
            )
        )
    if "create_and_update_sap_business_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSAPBusinessPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sap_business_partner_action"]
            )
        )
    if "share_sap_business_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSAPBusinessPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sap_business_partner_action"]
            )
        )
    if "use_sap_business_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSAPBusinessPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sap_business_partner_action"]
            )
        )
    if "sap_product_master_data_action" in value:
        import capo_quicksight.types.capability_state

        out["SAPProductMasterDataAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sap_product_master_data_action"]
            )
        )
    if "create_and_update_sap_product_master_data_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSAPProductMasterDataAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sap_product_master_data_action"]
            )
        )
    if "share_sap_product_master_data_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSAPProductMasterDataAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sap_product_master_data_action"]
            )
        )
    if "use_sap_product_master_data_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSAPProductMasterDataAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sap_product_master_data_action"]
            )
        )
    if "sap_physical_inventory_action" in value:
        import capo_quicksight.types.capability_state

        out["SAPPhysicalInventoryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sap_physical_inventory_action"]
            )
        )
    if "create_and_update_sap_physical_inventory_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSAPPhysicalInventoryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sap_physical_inventory_action"]
            )
        )
    if "share_sap_physical_inventory_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSAPPhysicalInventoryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sap_physical_inventory_action"]
            )
        )
    if "use_sap_physical_inventory_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSAPPhysicalInventoryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sap_physical_inventory_action"]
            )
        )
    if "sap_bill_of_material_action" in value:
        import capo_quicksight.types.capability_state

        out["SAPBillOfMaterialAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sap_bill_of_material_action"]
            )
        )
    if "create_and_update_sap_bill_of_material_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSAPBillOfMaterialAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sap_bill_of_material_action"]
            )
        )
    if "share_sap_bill_of_material_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSAPBillOfMaterialAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sap_bill_of_material_action"]
            )
        )
    if "use_sap_bill_of_material_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSAPBillOfMaterialAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sap_bill_of_material_action"]
            )
        )
    if "sap_material_stock_action" in value:
        import capo_quicksight.types.capability_state

        out["SAPMaterialStockAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sap_material_stock_action"]
            )
        )
    if "create_and_update_sap_material_stock_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSAPMaterialStockAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sap_material_stock_action"]
            )
        )
    if "share_sap_material_stock_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSAPMaterialStockAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sap_material_stock_action"]
            )
        )
    if "use_sap_material_stock_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSAPMaterialStockAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sap_material_stock_action"]
            )
        )
    if "fact_set_action" in value:
        import capo_quicksight.types.capability_state

        out["FactSetAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["fact_set_action"]
        )
    if "create_and_update_fact_set_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateFactSetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_fact_set_action"]
            )
        )
    if "share_fact_set_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareFactSetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_fact_set_action"]
            )
        )
    if "use_fact_set_action" in value:
        import capo_quicksight.types.capability_state

        out["UseFactSetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_fact_set_action"]
            )
        )
    if "amazon_s_three_action" in value:
        import capo_quicksight.types.capability_state

        out["AmazonSThreeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["amazon_s_three_action"]
            )
        )
    if "create_and_update_amazon_s_three_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAmazonSThreeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_amazon_s_three_action"]
            )
        )
    if "share_amazon_s_three_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAmazonSThreeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_amazon_s_three_action"]
            )
        )
    if "use_amazon_s_three_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAmazonSThreeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_amazon_s_three_action"]
            )
        )
    if "textract_action" in value:
        import capo_quicksight.types.capability_state

        out["TextractAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["textract_action"]
        )
    if "create_and_update_textract_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateTextractAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_textract_action"]
            )
        )
    if "share_textract_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareTextractAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_textract_action"]
            )
        )
    if "use_textract_action" in value:
        import capo_quicksight.types.capability_state

        out["UseTextractAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_textract_action"]
            )
        )
    if "comprehend_action" in value:
        import capo_quicksight.types.capability_state

        out["ComprehendAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["comprehend_action"]
            )
        )
    if "create_and_update_comprehend_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateComprehendAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_comprehend_action"]
            )
        )
    if "share_comprehend_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareComprehendAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_comprehend_action"]
            )
        )
    if "use_comprehend_action" in value:
        import capo_quicksight.types.capability_state

        out["UseComprehendAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_comprehend_action"]
            )
        )
    if "comprehend_medical_action" in value:
        import capo_quicksight.types.capability_state

        out["ComprehendMedicalAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["comprehend_medical_action"]
            )
        )
    if "create_and_update_comprehend_medical_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateComprehendMedicalAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_comprehend_medical_action"]
            )
        )
    if "share_comprehend_medical_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareComprehendMedicalAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_comprehend_medical_action"]
            )
        )
    if "use_comprehend_medical_action" in value:
        import capo_quicksight.types.capability_state

        out["UseComprehendMedicalAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_comprehend_medical_action"]
            )
        )
    if "amazon_bedrock_ars_action" in value:
        import capo_quicksight.types.capability_state

        out["AmazonBedrockARSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["amazon_bedrock_ars_action"]
            )
        )
    if "create_and_update_amazon_bedrock_ars_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAmazonBedrockARSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_amazon_bedrock_ars_action"]
            )
        )
    if "share_amazon_bedrock_ars_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAmazonBedrockARSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_amazon_bedrock_ars_action"]
            )
        )
    if "use_amazon_bedrock_ars_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAmazonBedrockARSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_amazon_bedrock_ars_action"]
            )
        )
    if "amazon_bedrock_fs_action" in value:
        import capo_quicksight.types.capability_state

        out["AmazonBedrockFSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["amazon_bedrock_fs_action"]
            )
        )
    if "create_and_update_amazon_bedrock_fs_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAmazonBedrockFSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_amazon_bedrock_fs_action"]
            )
        )
    if "share_amazon_bedrock_fs_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAmazonBedrockFSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_amazon_bedrock_fs_action"]
            )
        )
    if "use_amazon_bedrock_fs_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAmazonBedrockFSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_amazon_bedrock_fs_action"]
            )
        )
    if "amazon_bedrock_krs_action" in value:
        import capo_quicksight.types.capability_state

        out["AmazonBedrockKRSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["amazon_bedrock_krs_action"]
            )
        )
    if "create_and_update_amazon_bedrock_krs_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAmazonBedrockKRSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_amazon_bedrock_krs_action"]
            )
        )
    if "share_amazon_bedrock_krs_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAmazonBedrockKRSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_amazon_bedrock_krs_action"]
            )
        )
    if "use_amazon_bedrock_krs_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAmazonBedrockKRSAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_amazon_bedrock_krs_action"]
            )
        )
    if "mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["MCPAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["mcp_action"]
        )
    if "create_and_update_mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateMCPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_mcp_action"]
            )
        )
    if "share_mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareMCPAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_mcp_action"]
        )
    if "use_mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["UseMCPAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_mcp_action"]
        )
    if "local_mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["LocalMCPAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["local_mcp_action"]
        )
    if "create_and_update_local_mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateLocalMCPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_local_mcp_action"]
            )
        )
    if "use_local_mcp_action" in value:
        import capo_quicksight.types.capability_state

        out["UseLocalMCPAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_local_mcp_action"]
            )
        )
    if "open_api_action" in value:
        import capo_quicksight.types.capability_state

        out["OpenAPIAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["open_api_action"]
        )
    if "create_and_update_open_api_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateOpenAPIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_open_api_action"]
            )
        )
    if "share_open_api_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareOpenAPIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_open_api_action"]
            )
        )
    if "use_open_api_action" in value:
        import capo_quicksight.types.capability_state

        out["UseOpenAPIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_open_api_action"]
            )
        )
    if "sand_pgmi_action" in value:
        import capo_quicksight.types.capability_state

        out["SandPGMIAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["sand_pgmi_action"]
        )
    if "create_and_update_sand_pgmi_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSandPGMIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sand_pgmi_action"]
            )
        )
    if "share_sand_pgmi_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSandPGMIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sand_pgmi_action"]
            )
        )
    if "use_sand_pgmi_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSandPGMIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sand_pgmi_action"]
            )
        )
    if "sand_p_global_energy_action" in value:
        import capo_quicksight.types.capability_state

        out["SandPGlobalEnergyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sand_p_global_energy_action"]
            )
        )
    if "create_and_update_sand_p_global_energy_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSandPGlobalEnergyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_sand_p_global_energy_action"]
            )
        )
    if "share_sand_p_global_energy_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSandPGlobalEnergyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sand_p_global_energy_action"]
            )
        )
    if "use_sand_p_global_energy_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSandPGlobalEnergyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_sand_p_global_energy_action"]
            )
        )
    if "bamboo_hr_action" in value:
        import capo_quicksight.types.capability_state

        out["BambooHRAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["bamboo_hr_action"]
        )
    if "create_and_update_bamboo_hr_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateBambooHRAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_bamboo_hr_action"]
            )
        )
    if "share_bamboo_hr_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareBambooHRAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_bamboo_hr_action"]
            )
        )
    if "use_bamboo_hr_action" in value:
        import capo_quicksight.types.capability_state

        out["UseBambooHRAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_bamboo_hr_action"]
            )
        )
    if "box_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["BoxAgentAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["box_agent_action"]
        )
    if "create_and_update_box_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateBoxAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_box_agent_action"]
            )
        )
    if "share_box_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareBoxAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_box_agent_action"]
            )
        )
    if "use_box_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["UseBoxAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_box_agent_action"]
            )
        )
    if "canva_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["CanvaAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["canva_agent_action"]
            )
        )
    if "create_and_update_canva_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateCanvaAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_canva_agent_action"]
            )
        )
    if "share_canva_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareCanvaAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_canva_agent_action"]
            )
        )
    if "use_canva_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["UseCanvaAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_canva_agent_action"]
            )
        )
    if "github_action" in value:
        import capo_quicksight.types.capability_state

        out["GithubAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["github_action"]
        )
    if "create_and_update_github_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGithubAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_github_action"]
            )
        )
    if "share_github_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGithubAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_github_action"]
            )
        )
    if "use_github_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGithubAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_github_action"]
        )
    if "notion_action" in value:
        import capo_quicksight.types.capability_state

        out["NotionAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["notion_action"]
        )
    if "create_and_update_notion_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateNotionAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_notion_action"]
            )
        )
    if "share_notion_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareNotionAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_notion_action"]
            )
        )
    if "use_notion_action" in value:
        import capo_quicksight.types.capability_state

        out["UseNotionAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_notion_action"]
        )
    if "linear_action" in value:
        import capo_quicksight.types.capability_state

        out["LinearAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["linear_action"]
        )
    if "create_and_update_linear_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateLinearAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_linear_action"]
            )
        )
    if "share_linear_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareLinearAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_linear_action"]
            )
        )
    if "use_linear_action" in value:
        import capo_quicksight.types.capability_state

        out["UseLinearAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_linear_action"]
        )
    if "hugging_face_action" in value:
        import capo_quicksight.types.capability_state

        out["HuggingFaceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["hugging_face_action"]
            )
        )
    if "create_and_update_hugging_face_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateHuggingFaceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_hugging_face_action"]
            )
        )
    if "share_hugging_face_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareHuggingFaceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_hugging_face_action"]
            )
        )
    if "use_hugging_face_action" in value:
        import capo_quicksight.types.capability_state

        out["UseHuggingFaceAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_hugging_face_action"]
            )
        )
    if "monday_action" in value:
        import capo_quicksight.types.capability_state

        out["MondayAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["monday_action"]
        )
    if "create_and_update_monday_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateMondayAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_monday_action"]
            )
        )
    if "share_monday_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareMondayAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_monday_action"]
            )
        )
    if "use_monday_action" in value:
        import capo_quicksight.types.capability_state

        out["UseMondayAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_monday_action"]
        )
    if "hubspot_action" in value:
        import capo_quicksight.types.capability_state

        out["HubspotAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["hubspot_action"]
        )
    if "create_and_update_hubspot_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateHubspotAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_hubspot_action"]
            )
        )
    if "share_hubspot_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareHubspotAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_hubspot_action"]
            )
        )
    if "use_hubspot_action" in value:
        import capo_quicksight.types.capability_state

        out["UseHubspotAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_hubspot_action"]
            )
        )
    if "intercom_action" in value:
        import capo_quicksight.types.capability_state

        out["IntercomAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["intercom_action"]
        )
    if "create_and_update_intercom_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateIntercomAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_intercom_action"]
            )
        )
    if "share_intercom_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareIntercomAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_intercom_action"]
            )
        )
    if "use_intercom_action" in value:
        import capo_quicksight.types.capability_state

        out["UseIntercomAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_intercom_action"]
            )
        )
    if "new_relic_action" in value:
        import capo_quicksight.types.capability_state

        out["NewRelicAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["new_relic_action"]
        )
    if "create_and_update_new_relic_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateNewRelicAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_new_relic_action"]
            )
        )
    if "share_new_relic_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareNewRelicAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_new_relic_action"]
            )
        )
    if "use_new_relic_action" in value:
        import capo_quicksight.types.capability_state

        out["UseNewRelicAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_new_relic_action"]
            )
        )
    if "pager_duty_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["PagerDutyAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["pager_duty_agent_action"]
            )
        )
    if "create_and_update_pager_duty_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdatePagerDutyAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_pager_duty_agent_action"]
            )
        )
    if "share_pager_duty_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["SharePagerDutyAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_pager_duty_agent_action"]
            )
        )
    if "use_pager_duty_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["UsePagerDutyAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_pager_duty_agent_action"]
            )
        )
    if "visier_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["VisierAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["visier_agent_action"]
            )
        )
    if "create_and_update_visier_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateVisierAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_visier_agent_action"]
            )
        )
    if "share_visier_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareVisierAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_visier_agent_action"]
            )
        )
    if "use_visier_agent_action" in value:
        import capo_quicksight.types.capability_state

        out["UseVisierAgentAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_visier_agent_action"]
            )
        )
    if "zoom_action" in value:
        import capo_quicksight.types.capability_state

        out["ZoomAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["zoom_action"]
        )
    if "create_and_update_zoom_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateZoomAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_zoom_action"]
            )
        )
    if "share_zoom_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareZoomAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_zoom_action"]
        )
    if "use_zoom_action" in value:
        import capo_quicksight.types.capability_state

        out["UseZoomAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_zoom_action"]
        )
    if "snow_flake_action" in value:
        import capo_quicksight.types.capability_state

        out["SnowFlakeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["snow_flake_action"]
        )
    if "create_and_update_snow_flake_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateSnowFlakeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_snow_flake_action"]
            )
        )
    if "share_snow_flake_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareSnowFlakeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_snow_flake_action"]
            )
        )
    if "use_snow_flake_action" in value:
        import capo_quicksight.types.capability_state

        out["UseSnowFlakeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_snow_flake_action"]
            )
        )
    if "zapier_action" in value:
        import capo_quicksight.types.capability_state

        out["ZapierAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["zapier_action"]
        )
    if "create_and_update_zapier_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateZapierAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_zapier_action"]
            )
        )
    if "share_zapier_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareZapierAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_zapier_action"]
            )
        )
    if "use_zapier_action" in value:
        import capo_quicksight.types.capability_state

        out["UseZapierAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_zapier_action"]
        )
    if "airtable_action" in value:
        import capo_quicksight.types.capability_state

        out["AirtableAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["airtable_action"]
        )
    if "create_and_update_airtable_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAirtableAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_airtable_action"]
            )
        )
    if "share_airtable_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAirtableAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_airtable_action"]
            )
        )
    if "use_airtable_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAirtableAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_airtable_action"]
            )
        )
    if "dropbox_action" in value:
        import capo_quicksight.types.capability_state

        out["DropboxAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["dropbox_action"]
        )
    if "create_and_update_dropbox_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateDropboxAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_dropbox_action"]
            )
        )
    if "share_dropbox_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareDropboxAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_dropbox_action"]
            )
        )
    if "use_dropbox_action" in value:
        import capo_quicksight.types.capability_state

        out["UseDropboxAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_dropbox_action"]
            )
        )
    if "gmail_action" in value:
        import capo_quicksight.types.capability_state

        out["GmailAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["gmail_action"]
        )
    if "create_and_update_gmail_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGmailAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_gmail_action"]
            )
        )
    if "share_gmail_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGmailAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_gmail_action"]
            )
        )
    if "use_gmail_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGmailAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_gmail_action"]
        )
    if "google_analytics_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleAnalyticsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_analytics_action"]
            )
        )
    if "create_and_update_google_analytics_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleAnalyticsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_analytics_action"]
            )
        )
    if "share_google_analytics_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleAnalyticsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_analytics_action"]
            )
        )
    if "use_google_analytics_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleAnalyticsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_analytics_action"]
            )
        )
    if "google_docs_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleDocsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_docs_action"]
            )
        )
    if "create_and_update_google_docs_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleDocsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_docs_action"]
            )
        )
    if "share_google_docs_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleDocsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_docs_action"]
            )
        )
    if "use_google_docs_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleDocsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_docs_action"]
            )
        )
    if "google_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_drive_action"]
            )
        )
    if "create_and_update_google_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_drive_action"]
            )
        )
    if "share_google_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_drive_action"]
            )
        )
    if "use_google_drive_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleDriveAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_drive_action"]
            )
        )
    if "google_meet_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleMeetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_meet_action"]
            )
        )
    if "create_and_update_google_meet_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleMeetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_meet_action"]
            )
        )
    if "share_google_meet_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleMeetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_meet_action"]
            )
        )
    if "use_google_meet_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleMeetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_meet_action"]
            )
        )
    if "google_sheets_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleSheetsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_sheets_action"]
            )
        )
    if "create_and_update_google_sheets_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleSheetsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_sheets_action"]
            )
        )
    if "share_google_sheets_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleSheetsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_sheets_action"]
            )
        )
    if "use_google_sheets_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleSheetsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_sheets_action"]
            )
        )
    if "google_slides_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleSlidesAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_slides_action"]
            )
        )
    if "create_and_update_google_slides_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleSlidesAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_slides_action"]
            )
        )
    if "share_google_slides_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleSlidesAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_slides_action"]
            )
        )
    if "use_google_slides_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleSlidesAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_slides_action"]
            )
        )
    if "quick_books_action" in value:
        import capo_quicksight.types.capability_state

        out["QuickBooksAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["quick_books_action"]
            )
        )
    if "create_and_update_quick_books_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateQuickBooksAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_quick_books_action"]
            )
        )
    if "share_quick_books_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareQuickBooksAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_quick_books_action"]
            )
        )
    if "use_quick_books_action" in value:
        import capo_quicksight.types.capability_state

        out["UseQuickBooksAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_quick_books_action"]
            )
        )
    if "figma_action" in value:
        import capo_quicksight.types.capability_state

        out["FigmaAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["figma_action"]
        )
    if "create_and_update_figma_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateFigmaAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_figma_action"]
            )
        )
    if "share_figma_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareFigmaAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_figma_action"]
            )
        )
    if "use_figma_action" in value:
        import capo_quicksight.types.capability_state

        out["UseFigmaAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_figma_action"]
        )
    if "whats_app_action" in value:
        import capo_quicksight.types.capability_state

        out["WhatsAppAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["whats_app_action"]
        )
    if "create_and_update_whats_app_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateWhatsAppAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_whats_app_action"]
            )
        )
    if "share_whats_app_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareWhatsAppAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_whats_app_action"]
            )
        )
    if "use_whats_app_action" in value:
        import capo_quicksight.types.capability_state

        out["UseWhatsAppAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_whats_app_action"]
            )
        )
    if "google_chat_action" in value:
        import capo_quicksight.types.capability_state

        out["GoogleChatAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_chat_action"]
            )
        )
    if "create_and_update_google_chat_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGoogleChatAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_google_chat_action"]
            )
        )
    if "share_google_chat_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleChatAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_chat_action"]
            )
        )
    if "use_google_chat_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGoogleChatAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_google_chat_action"]
            )
        )
    if "one_note_action" in value:
        import capo_quicksight.types.capability_state

        out["OneNoteAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["one_note_action"]
        )
    if "create_and_update_one_note_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateOneNoteAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_one_note_action"]
            )
        )
    if "share_one_note_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareOneNoteAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_one_note_action"]
            )
        )
    if "use_one_note_action" in value:
        import capo_quicksight.types.capability_state

        out["UseOneNoteAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_one_note_action"]
            )
        )
    if "shopify_action" in value:
        import capo_quicksight.types.capability_state

        out["ShopifyAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["shopify_action"]
        )
    if "create_and_update_shopify_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateShopifyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_shopify_action"]
            )
        )
    if "share_shopify_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareShopifyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_shopify_action"]
            )
        )
    if "use_shopify_action" in value:
        import capo_quicksight.types.capability_state

        out["UseShopifyAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_shopify_action"]
            )
        )
    if "adobe_action" in value:
        import capo_quicksight.types.capability_state

        out["AdobeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["adobe_action"]
        )
    if "create_and_update_adobe_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAdobeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_adobe_action"]
            )
        )
    if "share_adobe_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAdobeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_adobe_action"]
            )
        )
    if "use_adobe_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAdobeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_adobe_action"]
        )
    if "cisco_webex_vidcast_action" in value:
        import capo_quicksight.types.capability_state

        out["CiscoWebexVidcastAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["cisco_webex_vidcast_action"]
            )
        )
    if "create_and_update_cisco_webex_vidcast_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateCiscoWebexVidcastAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_cisco_webex_vidcast_action"]
            )
        )
    if "share_cisco_webex_vidcast_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareCiscoWebexVidcastAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_cisco_webex_vidcast_action"]
            )
        )
    if "use_cisco_webex_vidcast_action" in value:
        import capo_quicksight.types.capability_state

        out["UseCiscoWebexVidcastAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_cisco_webex_vidcast_action"]
            )
        )
    if "cisco_webex_meetings_action" in value:
        import capo_quicksight.types.capability_state

        out["CiscoWebexMeetingsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["cisco_webex_meetings_action"]
            )
        )
    if "create_and_update_cisco_webex_meetings_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateCiscoWebexMeetingsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_cisco_webex_meetings_action"]
            )
        )
    if "share_cisco_webex_meetings_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareCiscoWebexMeetingsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_cisco_webex_meetings_action"]
            )
        )
    if "use_cisco_webex_meetings_action" in value:
        import capo_quicksight.types.capability_state

        out["UseCiscoWebexMeetingsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_cisco_webex_meetings_action"]
            )
        )
    if "dun_and_bradstreet_action" in value:
        import capo_quicksight.types.capability_state

        out["DunAndBradstreetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["dun_and_bradstreet_action"]
            )
        )
    if "create_and_update_dun_and_bradstreet_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateDunAndBradstreetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_dun_and_bradstreet_action"]
            )
        )
    if "share_dun_and_bradstreet_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareDunAndBradstreetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_dun_and_bradstreet_action"]
            )
        )
    if "use_dun_and_bradstreet_action" in value:
        import capo_quicksight.types.capability_state

        out["UseDunAndBradstreetAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_dun_and_bradstreet_action"]
            )
        )
    if "hg_insights_action" in value:
        import capo_quicksight.types.capability_state

        out["HGInsightsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["hg_insights_action"]
            )
        )
    if "create_and_update_hg_insights_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateHGInsightsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_hg_insights_action"]
            )
        )
    if "share_hg_insights_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareHGInsightsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_hg_insights_action"]
            )
        )
    if "use_hg_insights_action" in value:
        import capo_quicksight.types.capability_state

        out["UseHGInsightsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_hg_insights_action"]
            )
        )
    if "zoom_info_action" in value:
        import capo_quicksight.types.capability_state

        out["ZoomInfoAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["zoom_info_action"]
        )
    if "create_and_update_zoom_info_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateZoomInfoAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_zoom_info_action"]
            )
        )
    if "share_zoom_info_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareZoomInfoAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_zoom_info_action"]
            )
        )
    if "use_zoom_info_action" in value:
        import capo_quicksight.types.capability_state

        out["UseZoomInfoAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_zoom_info_action"]
            )
        )
    if "moodys_action" in value:
        import capo_quicksight.types.capability_state

        out["MoodysAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["moodys_action"]
        )
    if "create_and_update_moodys_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateMoodysAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_moodys_action"]
            )
        )
    if "share_moodys_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareMoodysAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_moodys_action"]
            )
        )
    if "use_moodys_action" in value:
        import capo_quicksight.types.capability_state

        out["UseMoodysAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_moodys_action"]
        )
    if "bee_action" in value:
        import capo_quicksight.types.capability_state

        out["BeeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["bee_action"]
        )
    if "create_and_update_bee_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateBeeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_bee_action"]
            )
        )
    if "share_bee_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareBeeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_bee_action"]
        )
    if "use_bee_action" in value:
        import capo_quicksight.types.capability_state

        out["UseBeeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_bee_action"]
        )
    if "gong_action" in value:
        import capo_quicksight.types.capability_state

        out["GongAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["gong_action"]
        )
    if "create_and_update_gong_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateGongAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_gong_action"]
            )
        )
    if "share_gong_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareGongAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_gong_action"]
        )
    if "use_gong_action" in value:
        import capo_quicksight.types.capability_state

        out["UseGongAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_gong_action"]
        )
    if "amplitude_action" in value:
        import capo_quicksight.types.capability_state

        out["AmplitudeAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["amplitude_action"]
        )
    if "create_and_update_amplitude_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAmplitudeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_amplitude_action"]
            )
        )
    if "share_amplitude_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAmplitudeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_amplitude_action"]
            )
        )
    if "use_amplitude_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAmplitudeAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_amplitude_action"]
            )
        )
    if "amazon_selling_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["AmazonSellingPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["amazon_selling_partner_action"]
            )
        )
    if "create_and_update_amazon_selling_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAmazonSellingPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_amazon_selling_partner_action"]
            )
        )
    if "share_amazon_selling_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAmazonSellingPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_amazon_selling_partner_action"]
            )
        )
    if "use_amazon_selling_partner_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAmazonSellingPartnerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_amazon_selling_partner_action"]
            )
        )
    if "docusign_action" in value:
        import capo_quicksight.types.capability_state

        out["DocusignAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["docusign_action"]
        )
    if "create_and_update_docusign_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateDocusignAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_docusign_action"]
            )
        )
    if "share_docusign_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareDocusignAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_docusign_action"]
            )
        )
    if "use_docusign_action" in value:
        import capo_quicksight.types.capability_state

        out["UseDocusignAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_docusign_action"]
            )
        )
    if "epiq_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["EpiqAIAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["epiq_ai_action"]
        )
    if "create_and_update_epiq_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateEpiqAIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_epiq_ai_action"]
            )
        )
    if "share_epiq_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareEpiqAIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_epiq_ai_action"]
            )
        )
    if "use_epiq_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["UseEpiqAIAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_epiq_ai_action"]
        )
    if "informatica_catalog_discovery_action" in value:
        import capo_quicksight.types.capability_state

        out["InformaticaCatalogDiscoveryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["informatica_catalog_discovery_action"]
            )
        )
    if "create_and_update_informatica_catalog_discovery_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateInformaticaCatalogDiscoveryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_informatica_catalog_discovery_action"]
            )
        )
    if "share_informatica_catalog_discovery_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareInformaticaCatalogDiscoveryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_informatica_catalog_discovery_action"]
            )
        )
    if "use_informatica_catalog_discovery_action" in value:
        import capo_quicksight.types.capability_state

        out["UseInformaticaCatalogDiscoveryAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_informatica_catalog_discovery_action"]
            )
        )
    if "informatica_data_explorer_action" in value:
        import capo_quicksight.types.capability_state

        out["InformaticaDataExplorerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["informatica_data_explorer_action"]
            )
        )
    if "create_and_update_informatica_data_explorer_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateInformaticaDataExplorerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_informatica_data_explorer_action"]
            )
        )
    if "share_informatica_data_explorer_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareInformaticaDataExplorerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_informatica_data_explorer_action"]
            )
        )
    if "use_informatica_data_explorer_action" in value:
        import capo_quicksight.types.capability_state

        out["UseInformaticaDataExplorerAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_informatica_data_explorer_action"]
            )
        )
    if "net_documents_action" in value:
        import capo_quicksight.types.capability_state

        out["NetDocumentsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["net_documents_action"]
            )
        )
    if "create_and_update_net_documents_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateNetDocumentsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_net_documents_action"]
            )
        )
    if "share_net_documents_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareNetDocumentsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_net_documents_action"]
            )
        )
    if "use_net_documents_action" in value:
        import capo_quicksight.types.capability_state

        out["UseNetDocumentsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_net_documents_action"]
            )
        )
    if "verisk_action" in value:
        import capo_quicksight.types.capability_state

        out["VeriskAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["verisk_action"]
        )
    if "create_and_update_verisk_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateVeriskAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_verisk_action"]
            )
        )
    if "share_verisk_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareVeriskAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_verisk_action"]
            )
        )
    if "use_verisk_action" in value:
        import capo_quicksight.types.capability_state

        out["UseVeriskAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_verisk_action"]
        )
    if "harvey_legal_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["HarveyLegalAIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["harvey_legal_ai_action"]
            )
        )
    if "create_and_update_harvey_legal_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateHarveyLegalAIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_harvey_legal_ai_action"]
            )
        )
    if "share_harvey_legal_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareHarveyLegalAIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_harvey_legal_ai_action"]
            )
        )
    if "use_harvey_legal_ai_action" in value:
        import capo_quicksight.types.capability_state

        out["UseHarveyLegalAIAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_harvey_legal_ai_action"]
            )
        )
    if "aws_events_central_action" in value:
        import capo_quicksight.types.capability_state

        out["AWSEventsCentralAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["aws_events_central_action"]
            )
        )
    if "create_and_update_aws_events_central_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateAWSEventsCentralAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_aws_events_central_action"]
            )
        )
    if "share_aws_events_central_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareAWSEventsCentralAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_aws_events_central_action"]
            )
        )
    if "use_aws_events_central_action" in value:
        import capo_quicksight.types.capability_state

        out["UseAWSEventsCentralAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_aws_events_central_action"]
            )
        )
    if "tableau_action" in value:
        import capo_quicksight.types.capability_state

        out["TableauAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["tableau_action"]
        )
    if "create_and_update_tableau_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateTableauAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_tableau_action"]
            )
        )
    if "share_tableau_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareTableauAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_tableau_action"]
            )
        )
    if "use_tableau_action" in value:
        import capo_quicksight.types.capability_state

        out["UseTableauAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_tableau_action"]
            )
        )
    if "clio_action" in value:
        import capo_quicksight.types.capability_state

        out["ClioAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["clio_action"]
        )
    if "create_and_update_clio_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateClioAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_clio_action"]
            )
        )
    if "share_clio_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareClioAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_clio_action"]
        )
    if "use_clio_action" in value:
        import capo_quicksight.types.capability_state

        out["UseClioAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_clio_action"]
        )
    if "legora_action" in value:
        import capo_quicksight.types.capability_state

        out["LegoraAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["legora_action"]
        )
    if "create_and_update_legora_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateLegoraAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_legora_action"]
            )
        )
    if "share_legora_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareLegoraAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_legora_action"]
            )
        )
    if "use_legora_action" in value:
        import capo_quicksight.types.capability_state

        out["UseLegoraAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_legora_action"]
        )
    if "meta_ads_action" in value:
        import capo_quicksight.types.capability_state

        out["MetaAdsAction"] = capo_quicksight.types.capability_state._serialize_json(
            value["meta_ads_action"]
        )
    if "create_and_update_meta_ads_action" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateMetaAdsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_meta_ads_action"]
            )
        )
    if "share_meta_ads_action" in value:
        import capo_quicksight.types.capability_state

        out["ShareMetaAdsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_meta_ads_action"]
            )
        )
    if "use_meta_ads_action" in value:
        import capo_quicksight.types.capability_state

        out["UseMetaAdsAction"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_meta_ads_action"]
            )
        )
    if "topic" in value:
        import capo_quicksight.types.capability_state

        out["Topic"] = capo_quicksight.types.capability_state._serialize_json(
            value["topic"]
        )
    if "edit_visual_with_q" in value:
        import capo_quicksight.types.capability_state

        out["EditVisualWithQ"] = capo_quicksight.types.capability_state._serialize_json(
            value["edit_visual_with_q"]
        )
    if "build_calculated_field_with_q" in value:
        import capo_quicksight.types.capability_state

        out["BuildCalculatedFieldWithQ"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["build_calculated_field_with_q"]
            )
        )
    if "create_dashboard_executive_summary_with_q" in value:
        import capo_quicksight.types.capability_state

        out["CreateDashboardExecutiveSummaryWithQ"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_dashboard_executive_summary_with_q"]
            )
        )
    if "space" in value:
        import capo_quicksight.types.capability_state

        out["Space"] = capo_quicksight.types.capability_state._serialize_json(
            value["space"]
        )
    if "create_spaces" in value:
        import capo_quicksight.types.capability_state

        out["CreateSpaces"] = capo_quicksight.types.capability_state._serialize_json(
            value["create_spaces"]
        )
    if "share_spaces" in value:
        import capo_quicksight.types.capability_state

        out["ShareSpaces"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_spaces"]
        )
    if "chat_agent" in value:
        import capo_quicksight.types.capability_state

        out["ChatAgent"] = capo_quicksight.types.capability_state._serialize_json(
            value["chat_agent"]
        )
    if "create_chat_agents" in value:
        import capo_quicksight.types.capability_state

        out["CreateChatAgents"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_chat_agents"]
            )
        )
    if "share_chat_agents" in value:
        import capo_quicksight.types.capability_state

        out["ShareChatAgents"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_chat_agents"]
        )
    if "research" in value:
        import capo_quicksight.types.capability_state

        out["Research"] = capo_quicksight.types.capability_state._serialize_json(
            value["research"]
        )
    if "self_upgrade_user_role" in value:
        import capo_quicksight.types.capability_state

        out["SelfUpgradeUserRole"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["self_upgrade_user_role"]
            )
        )
    if "extension" in value:
        import capo_quicksight.types.capability_state

        out["Extension"] = capo_quicksight.types.capability_state._serialize_json(
            value["extension"]
        )
    if "use_browser_extension" in value:
        import capo_quicksight.types.capability_state

        out["UseBrowserExtension"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_browser_extension"]
            )
        )
    if "use_word_add_in_extension" in value:
        import capo_quicksight.types.capability_state

        out["UseWordAddInExtension"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_word_add_in_extension"]
            )
        )
    if "use_outlook_add_in_extension" in value:
        import capo_quicksight.types.capability_state

        out["UseOutlookAddInExtension"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_outlook_add_in_extension"]
            )
        )
    if "use_excel_add_in_extension" in value:
        import capo_quicksight.types.capability_state

        out["UseExcelAddInExtension"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_excel_add_in_extension"]
            )
        )
    if "use_powerpoint_add_in_extension" in value:
        import capo_quicksight.types.capability_state

        out["UsePowerpointAddInExtension"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_powerpoint_add_in_extension"]
            )
        )
    if "manage_shared_folders" in value:
        import capo_quicksight.types.capability_state

        out["ManageSharedFolders"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["manage_shared_folders"]
            )
        )
    if "generate_analyses" in value:
        import capo_quicksight.types.capability_state

        out["GenerateAnalyses"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["generate_analyses"]
            )
        )
    if "story" in value:
        import capo_quicksight.types.capability_state

        out["Story"] = capo_quicksight.types.capability_state._serialize_json(
            value["story"]
        )
    if "scenario" in value:
        import capo_quicksight.types.capability_state

        out["Scenario"] = capo_quicksight.types.capability_state._serialize_json(
            value["scenario"]
        )
    if "trigger" in value:
        import capo_quicksight.types.capability_state

        out["Trigger"] = capo_quicksight.types.capability_state._serialize_json(
            value["trigger"]
        )
    if "schedule_trigger" in value:
        import capo_quicksight.types.capability_state

        out["ScheduleTrigger"] = capo_quicksight.types.capability_state._serialize_json(
            value["schedule_trigger"]
        )
    if "inbound_email_trigger" in value:
        import capo_quicksight.types.capability_state

        out["InboundEmailTrigger"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["inbound_email_trigger"]
            )
        )
    if "quick_event_trigger" in value:
        import capo_quicksight.types.capability_state

        out["QuickEventTrigger"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["quick_event_trigger"]
            )
        )
    if "file_data_source" in value:
        import capo_quicksight.types.capability_state

        out["FileDataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["file_data_source"]
        )
    if "create_file_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateFileDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_file_data_source"]
            )
        )
    if "update_file_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateFileDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_file_data_source"]
            )
        )
    if "share_file_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareFileDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_file_data_source"]
            )
        )
    if "s3_data_source" in value:
        import capo_quicksight.types.capability_state

        out["S3DataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["s3_data_source"]
        )
    if "create_s3_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateS3DataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_s3_data_source"]
            )
        )
    if "update_s3_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateS3DataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_s3_data_source"]
            )
        )
    if "share_s3_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareS3DataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_s3_data_source"]
            )
        )
    if "s3_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["S3AnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["s3_analytics_data_source"]
            )
        )
    if "create_s3_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateS3AnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_s3_analytics_data_source"]
            )
        )
    if "update_s3_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateS3AnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_s3_analytics_data_source"]
            )
        )
    if "share_s3_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareS3AnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_s3_analytics_data_source"]
            )
        )
    if "s3_tables_data_source" in value:
        import capo_quicksight.types.capability_state

        out["S3TablesDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["s3_tables_data_source"]
            )
        )
    if "create_s3_tables_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateS3TablesDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_s3_tables_data_source"]
            )
        )
    if "update_s3_tables_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateS3TablesDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_s3_tables_data_source"]
            )
        )
    if "share_s3_tables_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareS3TablesDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_s3_tables_data_source"]
            )
        )
    if "athena_data_source" in value:
        import capo_quicksight.types.capability_state

        out["AthenaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["athena_data_source"]
            )
        )
    if "create_athena_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateAthenaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_athena_data_source"]
            )
        )
    if "update_athena_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateAthenaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_athena_data_source"]
            )
        )
    if "share_athena_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareAthenaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_athena_data_source"]
            )
        )
    if "rds_data_source" in value:
        import capo_quicksight.types.capability_state

        out["RdsDataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["rds_data_source"]
        )
    if "create_rds_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateRdsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_rds_data_source"]
            )
        )
    if "update_rds_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateRdsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_rds_data_source"]
            )
        )
    if "share_rds_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareRdsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_rds_data_source"]
            )
        )
    if "redshift_auto_discovered_data_source" in value:
        import capo_quicksight.types.capability_state

        out["RedshiftAutoDiscoveredDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["redshift_auto_discovered_data_source"]
            )
        )
    if "create_redshift_auto_discovered_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateRedshiftAutoDiscoveredDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_redshift_auto_discovered_data_source"]
            )
        )
    if "update_redshift_auto_discovered_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateRedshiftAutoDiscoveredDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_redshift_auto_discovered_data_source"]
            )
        )
    if "share_redshift_auto_discovered_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareRedshiftAutoDiscoveredDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_redshift_auto_discovered_data_source"]
            )
        )
    if "redshift_manual_data_source" in value:
        import capo_quicksight.types.capability_state

        out["RedshiftManualDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["redshift_manual_data_source"]
            )
        )
    if "create_redshift_manual_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateRedshiftManualDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_redshift_manual_data_source"]
            )
        )
    if "update_redshift_manual_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateRedshiftManualDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_redshift_manual_data_source"]
            )
        )
    if "share_redshift_manual_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareRedshiftManualDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_redshift_manual_data_source"]
            )
        )
    if "open_search_data_source" in value:
        import capo_quicksight.types.capability_state

        out["OpenSearchDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["open_search_data_source"]
            )
        )
    if "create_open_search_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateOpenSearchDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_open_search_data_source"]
            )
        )
    if "update_open_search_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateOpenSearchDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_open_search_data_source"]
            )
        )
    if "share_open_search_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareOpenSearchDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_open_search_data_source"]
            )
        )
    if "timestream_data_source" in value:
        import capo_quicksight.types.capability_state

        out["TimestreamDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["timestream_data_source"]
            )
        )
    if "create_timestream_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateTimestreamDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_timestream_data_source"]
            )
        )
    if "update_timestream_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateTimestreamDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_timestream_data_source"]
            )
        )
    if "share_timestream_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareTimestreamDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_timestream_data_source"]
            )
        )
    if "aurora_data_source" in value:
        import capo_quicksight.types.capability_state

        out["AuroraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["aurora_data_source"]
            )
        )
    if "create_aurora_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateAuroraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_aurora_data_source"]
            )
        )
    if "update_aurora_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateAuroraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_aurora_data_source"]
            )
        )
    if "share_aurora_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareAuroraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_aurora_data_source"]
            )
        )
    if "my_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["MySqlDataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["my_sql_data_source"]
        )
    if "create_my_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateMySqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_my_sql_data_source"]
            )
        )
    if "update_my_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateMySqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_my_sql_data_source"]
            )
        )
    if "share_my_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareMySqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_my_sql_data_source"]
            )
        )
    if "postgre_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["PostgreSqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["postgre_sql_data_source"]
            )
        )
    if "create_postgre_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreatePostgreSqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_postgre_sql_data_source"]
            )
        )
    if "update_postgre_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdatePostgreSqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_postgre_sql_data_source"]
            )
        )
    if "share_postgre_sql_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SharePostgreSqlDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_postgre_sql_data_source"]
            )
        )
    if "oracle_data_source" in value:
        import capo_quicksight.types.capability_state

        out["OracleDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["oracle_data_source"]
            )
        )
    if "create_oracle_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateOracleDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_oracle_data_source"]
            )
        )
    if "update_oracle_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateOracleDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_oracle_data_source"]
            )
        )
    if "share_oracle_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareOracleDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_oracle_data_source"]
            )
        )
    if "sql_server_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SqlServerDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sql_server_data_source"]
            )
        )
    if "create_sql_server_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateSqlServerDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_sql_server_data_source"]
            )
        )
    if "update_sql_server_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateSqlServerDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_sql_server_data_source"]
            )
        )
    if "share_sql_server_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareSqlServerDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sql_server_data_source"]
            )
        )
    if "maria_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["MariaDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["maria_db_data_source"]
            )
        )
    if "create_maria_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateMariaDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_maria_db_data_source"]
            )
        )
    if "update_maria_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateMariaDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_maria_db_data_source"]
            )
        )
    if "share_maria_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareMariaDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_maria_db_data_source"]
            )
        )
    if "snowflake_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SnowflakeDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["snowflake_data_source"]
            )
        )
    if "create_snowflake_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateSnowflakeDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_snowflake_data_source"]
            )
        )
    if "update_snowflake_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateSnowflakeDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_snowflake_data_source"]
            )
        )
    if "share_snowflake_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareSnowflakeDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_snowflake_data_source"]
            )
        )
    if "google_big_query_data_source" in value:
        import capo_quicksight.types.capability_state

        out["GoogleBigQueryDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_big_query_data_source"]
            )
        )
    if "create_google_big_query_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateGoogleBigQueryDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_google_big_query_data_source"]
            )
        )
    if "update_google_big_query_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateGoogleBigQueryDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_google_big_query_data_source"]
            )
        )
    if "share_google_big_query_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleBigQueryDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_big_query_data_source"]
            )
        )
    if "databricks_data_source" in value:
        import capo_quicksight.types.capability_state

        out["DatabricksDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["databricks_data_source"]
            )
        )
    if "create_databricks_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateDatabricksDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_databricks_data_source"]
            )
        )
    if "update_databricks_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateDatabricksDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_databricks_data_source"]
            )
        )
    if "share_databricks_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareDatabricksDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_databricks_data_source"]
            )
        )
    if "starburst_data_source" in value:
        import capo_quicksight.types.capability_state

        out["StarburstDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["starburst_data_source"]
            )
        )
    if "create_starburst_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateStarburstDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_starburst_data_source"]
            )
        )
    if "update_starburst_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateStarburstDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_starburst_data_source"]
            )
        )
    if "share_starburst_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareStarburstDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_starburst_data_source"]
            )
        )
    if "trino_data_source" in value:
        import capo_quicksight.types.capability_state

        out["TrinoDataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["trino_data_source"]
        )
    if "create_trino_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateTrinoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_trino_data_source"]
            )
        )
    if "update_trino_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateTrinoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_trino_data_source"]
            )
        )
    if "share_trino_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareTrinoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_trino_data_source"]
            )
        )
    if "impala_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ImpalaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["impala_data_source"]
            )
        )
    if "create_impala_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateImpalaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_impala_data_source"]
            )
        )
    if "update_impala_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateImpalaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_impala_data_source"]
            )
        )
    if "share_impala_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareImpalaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_impala_data_source"]
            )
        )
    if "teradata_data_source" in value:
        import capo_quicksight.types.capability_state

        out["TeradataDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["teradata_data_source"]
            )
        )
    if "create_teradata_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateTeradataDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_teradata_data_source"]
            )
        )
    if "update_teradata_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateTeradataDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_teradata_data_source"]
            )
        )
    if "share_teradata_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareTeradataDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_teradata_data_source"]
            )
        )
    if "presto_data_source" in value:
        import capo_quicksight.types.capability_state

        out["PrestoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["presto_data_source"]
            )
        )
    if "create_presto_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreatePrestoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_presto_data_source"]
            )
        )
    if "update_presto_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdatePrestoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_presto_data_source"]
            )
        )
    if "share_presto_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SharePrestoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_presto_data_source"]
            )
        )
    if "spark_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SparkDataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["spark_data_source"]
        )
    if "create_spark_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateSparkDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_spark_data_source"]
            )
        )
    if "update_spark_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateSparkDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_spark_data_source"]
            )
        )
    if "share_spark_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareSparkDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_spark_data_source"]
            )
        )
    if "exasol_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ExasolDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["exasol_data_source"]
            )
        )
    if "create_exasol_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateExasolDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_exasol_data_source"]
            )
        )
    if "update_exasol_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateExasolDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_exasol_data_source"]
            )
        )
    if "share_exasol_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareExasolDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_exasol_data_source"]
            )
        )
    if "db2_data_source" in value:
        import capo_quicksight.types.capability_state

        out["Db2DataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["db2_data_source"]
        )
    if "create_db2_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateDb2DataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_db2_data_source"]
            )
        )
    if "update_db2_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateDb2DataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_db2_data_source"]
            )
        )
    if "share_db2_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareDb2DataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_db2_data_source"]
            )
        )
    if "sap_hana_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SapHanaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["sap_hana_data_source"]
            )
        )
    if "create_sap_hana_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateSapHanaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_sap_hana_data_source"]
            )
        )
    if "update_sap_hana_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateSapHanaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_sap_hana_data_source"]
            )
        )
    if "share_sap_hana_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareSapHanaDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_sap_hana_data_source"]
            )
        )
    if "denodo_data_source" in value:
        import capo_quicksight.types.capability_state

        out["DenodoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["denodo_data_source"]
            )
        )
    if "create_denodo_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateDenodoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_denodo_data_source"]
            )
        )
    if "update_denodo_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateDenodoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_denodo_data_source"]
            )
        )
    if "share_denodo_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareDenodoDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_denodo_data_source"]
            )
        )
    if "dremio_data_source" in value:
        import capo_quicksight.types.capability_state

        out["DremioDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["dremio_data_source"]
            )
        )
    if "create_dremio_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateDremioDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_dremio_data_source"]
            )
        )
    if "update_dremio_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateDremioDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_dremio_data_source"]
            )
        )
    if "share_dremio_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareDremioDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_dremio_data_source"]
            )
        )
    if "salesforce_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SalesforceDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["salesforce_data_source"]
            )
        )
    if "create_salesforce_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateSalesforceDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_salesforce_data_source"]
            )
        )
    if "update_salesforce_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateSalesforceDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_salesforce_data_source"]
            )
        )
    if "share_salesforce_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareSalesforceDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_salesforce_data_source"]
            )
        )
    if "radiant_data_source" in value:
        import capo_quicksight.types.capability_state

        out["RadiantDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["radiant_data_source"]
            )
        )
    if "create_radiant_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateRadiantDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_radiant_data_source"]
            )
        )
    if "update_radiant_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateRadiantDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_radiant_data_source"]
            )
        )
    if "share_radiant_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareRadiantDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_radiant_data_source"]
            )
        )
    if "pay_pal_data_source" in value:
        import capo_quicksight.types.capability_state

        out["PayPalDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["pay_pal_data_source"]
            )
        )
    if "create_pay_pal_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreatePayPalDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_pay_pal_data_source"]
            )
        )
    if "update_pay_pal_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdatePayPalDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_pay_pal_data_source"]
            )
        )
    if "share_pay_pal_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SharePayPalDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_pay_pal_data_source"]
            )
        )
    if "square_data_source" in value:
        import capo_quicksight.types.capability_state

        out["SquareDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["square_data_source"]
            )
        )
    if "create_square_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateSquareDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_square_data_source"]
            )
        )
    if "update_square_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateSquareDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_square_data_source"]
            )
        )
    if "share_square_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareSquareDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_square_data_source"]
            )
        )
    if "git_hub_data_source" in value:
        import capo_quicksight.types.capability_state

        out["GitHubDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["git_hub_data_source"]
            )
        )
    if "create_git_hub_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateGitHubDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_git_hub_data_source"]
            )
        )
    if "update_git_hub_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateGitHubDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_git_hub_data_source"]
            )
        )
    if "share_git_hub_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareGitHubDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_git_hub_data_source"]
            )
        )
    if "twitter_data_source" in value:
        import capo_quicksight.types.capability_state

        out["TwitterDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["twitter_data_source"]
            )
        )
    if "create_twitter_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateTwitterDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_twitter_data_source"]
            )
        )
    if "update_twitter_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateTwitterDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_twitter_data_source"]
            )
        )
    if "share_twitter_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareTwitterDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_twitter_data_source"]
            )
        )
    if "jira_data_source" in value:
        import capo_quicksight.types.capability_state

        out["JiraDataSource"] = capo_quicksight.types.capability_state._serialize_json(
            value["jira_data_source"]
        )
    if "create_jira_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateJiraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_jira_data_source"]
            )
        )
    if "update_jira_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateJiraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_jira_data_source"]
            )
        )
    if "share_jira_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareJiraDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_jira_data_source"]
            )
        )
    if "service_now_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ServiceNowDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["service_now_data_source"]
            )
        )
    if "create_service_now_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateServiceNowDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_service_now_data_source"]
            )
        )
    if "update_service_now_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateServiceNowDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_service_now_data_source"]
            )
        )
    if "share_service_now_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareServiceNowDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_service_now_data_source"]
            )
        )
    if "adobe_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["AdobeAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["adobe_analytics_data_source"]
            )
        )
    if "create_adobe_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateAdobeAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_adobe_analytics_data_source"]
            )
        )
    if "update_adobe_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateAdobeAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_adobe_analytics_data_source"]
            )
        )
    if "share_adobe_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareAdobeAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_adobe_analytics_data_source"]
            )
        )
    if "google_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["GoogleAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_analytics_data_source"]
            )
        )
    if "create_google_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateGoogleAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_google_analytics_data_source"]
            )
        )
    if "update_google_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateGoogleAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_google_analytics_data_source"]
            )
        )
    if "share_google_analytics_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleAnalyticsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_analytics_data_source"]
            )
        )
    if "google_sheets_data_source" in value:
        import capo_quicksight.types.capability_state

        out["GoogleSheetsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["google_sheets_data_source"]
            )
        )
    if "create_google_sheets_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateGoogleSheetsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_google_sheets_data_source"]
            )
        )
    if "update_google_sheets_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateGoogleSheetsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_google_sheets_data_source"]
            )
        )
    if "share_google_sheets_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareGoogleSheetsDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_google_sheets_data_source"]
            )
        )
    if "document_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["DocumentDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["document_db_data_source"]
            )
        )
    if "create_document_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateDocumentDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_document_db_data_source"]
            )
        )
    if "update_document_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateDocumentDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_document_db_data_source"]
            )
        )
    if "share_document_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareDocumentDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_document_db_data_source"]
            )
        )
    if "mongo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["MongoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["mongo_db_data_source"]
            )
        )
    if "create_mongo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateMongoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_mongo_db_data_source"]
            )
        )
    if "update_mongo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateMongoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_mongo_db_data_source"]
            )
        )
    if "share_mongo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareMongoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_mongo_db_data_source"]
            )
        )
    if "mongo_atlas_data_source" in value:
        import capo_quicksight.types.capability_state

        out["MongoAtlasDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["mongo_atlas_data_source"]
            )
        )
    if "create_mongo_atlas_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateMongoAtlasDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_mongo_atlas_data_source"]
            )
        )
    if "update_mongo_atlas_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateMongoAtlasDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_mongo_atlas_data_source"]
            )
        )
    if "share_mongo_atlas_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareMongoAtlasDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_mongo_atlas_data_source"]
            )
        )
    if "dynamo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["DynamoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["dynamo_db_data_source"]
            )
        )
    if "create_dynamo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["CreateDynamoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_dynamo_db_data_source"]
            )
        )
    if "update_dynamo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["UpdateDynamoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["update_dynamo_db_data_source"]
            )
        )
    if "share_dynamo_db_data_source" in value:
        import capo_quicksight.types.capability_state

        out["ShareDynamoDbDataSource"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_dynamo_db_data_source"]
            )
        )
    if "remote_managed_browser_automation" in value:
        import capo_quicksight.types.capability_state

        out["RemoteManagedBrowserAutomation"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["remote_managed_browser_automation"]
            )
        )
    if "browser_automation" in value:
        import capo_quicksight.types.capability_state

        out["BrowserAutomation"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["browser_automation"]
            )
        )
    if "engram_builder" in value:
        import capo_quicksight.types.capability_state

        out["EngramBuilder"] = capo_quicksight.types.capability_state._serialize_json(
            value["engram_builder"]
        )
    if "knowledge_memory" in value:
        import capo_quicksight.types.capability_state

        out["KnowledgeMemory"] = capo_quicksight.types.capability_state._serialize_json(
            value["knowledge_memory"]
        )
    if "create_and_update_brand_kit" in value:
        import capo_quicksight.types.capability_state

        out["CreateAndUpdateBrandKit"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["create_and_update_brand_kit"]
            )
        )
    if "code_execution" in value:
        import capo_quicksight.types.capability_state

        out["CodeExecution"] = capo_quicksight.types.capability_state._serialize_json(
            value["code_execution"]
        )
    if "share_flows" in value:
        import capo_quicksight.types.capability_state

        out["ShareFlows"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_flows"]
        )
    if "share_flows_with_namespace" in value:
        import capo_quicksight.types.capability_state

        out["ShareFlowsWithNamespace"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_flows_with_namespace"]
            )
        )
    if "image_generation" in value:
        import capo_quicksight.types.capability_state

        out["ImageGeneration"] = capo_quicksight.types.capability_state._serialize_json(
            value["image_generation"]
        )
    if "task_management" in value:
        import capo_quicksight.types.capability_state

        out["TaskManagement"] = capo_quicksight.types.capability_state._serialize_json(
            value["task_management"]
        )
    if "quick_desktop" in value:
        import capo_quicksight.types.capability_state

        out["QuickDesktop"] = capo_quicksight.types.capability_state._serialize_json(
            value["quick_desktop"]
        )
    if "chat_notifications" in value:
        import capo_quicksight.types.capability_state

        out["ChatNotifications"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["chat_notifications"]
            )
        )
    if "skill" in value:
        import capo_quicksight.types.capability_state

        out["Skill"] = capo_quicksight.types.capability_state._serialize_json(
            value["skill"]
        )
    if "share_skill" in value:
        import capo_quicksight.types.capability_state

        out["ShareSkill"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_skill"]
        )
    if "share_skill_with_namespace" in value:
        import capo_quicksight.types.capability_state

        out["ShareSkillWithNamespace"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["share_skill_with_namespace"]
            )
        )
    if "plugin" in value:
        import capo_quicksight.types.capability_state

        out["Plugin"] = capo_quicksight.types.capability_state._serialize_json(
            value["plugin"]
        )
    if "share_plugin" in value:
        import capo_quicksight.types.capability_state

        out["SharePlugin"] = capo_quicksight.types.capability_state._serialize_json(
            value["share_plugin"]
        )
    if "use_smart_approvals" in value:
        import capo_quicksight.types.capability_state

        out["UseSmartApprovals"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["use_smart_approvals"]
            )
        )
    if "use_voice_mode" in value:
        import capo_quicksight.types.capability_state

        out["UseVoiceMode"] = capo_quicksight.types.capability_state._serialize_json(
            value["use_voice_mode"]
        )
    if "manage_triggers" in value:
        import capo_quicksight.types.capability_state

        out["ManageTriggers"] = capo_quicksight.types.capability_state._serialize_json(
            value["manage_triggers"]
        )
    if "briefing" in value:
        import capo_quicksight.types.capability_state

        out["Briefing"] = capo_quicksight.types.capability_state._serialize_json(
            value["briefing"]
        )
    if "acp_agents" in value:
        import capo_quicksight.types.capability_state

        out["ACPAgents"] = capo_quicksight.types.capability_state._serialize_json(
            value["acp_agents"]
        )
    if "set_skill_default_install" in value:
        import capo_quicksight.types.capability_state

        out["SetSkillDefaultInstall"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["set_skill_default_install"]
            )
        )
    if "set_skill_default_install_for_namespace" in value:
        import capo_quicksight.types.capability_state

        out["SetSkillDefaultInstallForNamespace"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["set_skill_default_install_for_namespace"]
            )
        )
    if "set_chat_agent_default_install" in value:
        import capo_quicksight.types.capability_state

        out["SetChatAgentDefaultInstall"] = (
            capo_quicksight.types.capability_state._serialize_json(
                value["set_chat_agent_default_install"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Capabilities:
    out: Capabilities = {}  # type: ignore[typeddict-item]
    if data.get("ExportToCsv") is not None:
        import capo_quicksight.types.capability_state

        out["export_to_csv"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ExportToCsv"]
        )
    if data.get("ExportToExcel") is not None:
        import capo_quicksight.types.capability_state

        out["export_to_excel"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ExportToExcel"]
            )
        )
    if data.get("ExportToPdf") is not None:
        import capo_quicksight.types.capability_state

        out["export_to_pdf"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ExportToPdf"]
        )
    if data.get("PrintReports") is not None:
        import capo_quicksight.types.capability_state

        out["print_reports"] = capo_quicksight.types.capability_state._deserialize_json(
            data["PrintReports"]
        )
    if data.get("CreateAndUpdateThemes") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_themes"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateThemes"]
            )
        )
    if data.get("AddOrRunAnomalyDetectionForAnalyses") is not None:
        import capo_quicksight.types.capability_state

        out["add_or_run_anomaly_detection_for_analyses"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AddOrRunAnomalyDetectionForAnalyses"]
            )
        )
    if data.get("ShareAnalyses") is not None:
        import capo_quicksight.types.capability_state

        out["share_analyses"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAnalyses"]
            )
        )
    if data.get("CreateAndUpdateDatasets") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_datasets"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateDatasets"]
            )
        )
    if data.get("ShareDatasets") is not None:
        import capo_quicksight.types.capability_state

        out["share_datasets"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDatasets"]
            )
        )
    if data.get("SubscribeDashboardEmailReports") is not None:
        import capo_quicksight.types.capability_state

        out["subscribe_dashboard_email_reports"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SubscribeDashboardEmailReports"]
            )
        )
    if data.get("CreateAndUpdateDashboardEmailReports") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_dashboard_email_reports"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateDashboardEmailReports"]
            )
        )
    if data.get("ShareDashboards") is not None:
        import capo_quicksight.types.capability_state

        out["share_dashboards"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDashboards"]
            )
        )
    if data.get("CreateAndUpdateThresholdAlerts") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_threshold_alerts"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateThresholdAlerts"]
            )
        )
    if data.get("RenameSharedFolders") is not None:
        import capo_quicksight.types.capability_state

        out["rename_shared_folders"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["RenameSharedFolders"]
            )
        )
    if data.get("CreateSharedFolders") is not None:
        import capo_quicksight.types.capability_state

        out["create_shared_folders"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSharedFolders"]
            )
        )
    if data.get("CreateAndUpdateDataSources") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_data_sources"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateDataSources"]
            )
        )
    if data.get("ShareDataSources") is not None:
        import capo_quicksight.types.capability_state

        out["share_data_sources"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDataSources"]
            )
        )
    if data.get("ViewAccountSPICECapacity") is not None:
        import capo_quicksight.types.capability_state

        out["view_account_spice_capacity"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ViewAccountSPICECapacity"]
            )
        )
    if data.get("CreateSPICEDataset") is not None:
        import capo_quicksight.types.capability_state

        out["create_spice_dataset"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSPICEDataset"]
            )
        )
    if data.get("ExportToPdfInScheduledReports") is not None:
        import capo_quicksight.types.capability_state

        out["export_to_pdf_in_scheduled_reports"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ExportToPdfInScheduledReports"]
            )
        )
    if data.get("ExportToCsvInScheduledReports") is not None:
        import capo_quicksight.types.capability_state

        out["export_to_csv_in_scheduled_reports"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ExportToCsvInScheduledReports"]
            )
        )
    if data.get("ExportToExcelInScheduledReports") is not None:
        import capo_quicksight.types.capability_state

        out["export_to_excel_in_scheduled_reports"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ExportToExcelInScheduledReports"]
            )
        )
    if data.get("IncludeContentInScheduledReportsEmail") is not None:
        import capo_quicksight.types.capability_state

        out["include_content_in_scheduled_reports_email"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["IncludeContentInScheduledReportsEmail"]
            )
        )
    if data.get("Dashboard") is not None:
        import capo_quicksight.types.capability_state

        out["dashboard"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Dashboard"]
        )
    if data.get("Analysis") is not None:
        import capo_quicksight.types.capability_state

        out["analysis"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Analysis"]
        )
    if data.get("Automate") is not None:
        import capo_quicksight.types.capability_state

        out["automate"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Automate"]
        )
    if data.get("Flow") is not None:
        import capo_quicksight.types.capability_state

        out["flow"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Flow"]
        )
    if data.get("Apps") is not None:
        import capo_quicksight.types.capability_state

        out["apps"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Apps"]
        )
    if data.get("CreateAndUpdateApps") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_apps"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateApps"]
            )
        )
    if data.get("ShareApps") is not None:
        import capo_quicksight.types.capability_state

        out["share_apps"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ShareApps"]
        )
    if data.get("InvokeAppsAIInference") is not None:
        import capo_quicksight.types.capability_state

        out["invoke_apps_ai_inference"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["InvokeAppsAIInference"]
            )
        )
    if data.get("AccessAppsNativeDataStore") is not None:
        import capo_quicksight.types.capability_state

        out["access_apps_native_data_store"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AccessAppsNativeDataStore"]
            )
        )
    if data.get("PublishWithoutApproval") is not None:
        import capo_quicksight.types.capability_state

        out["publish_without_approval"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PublishWithoutApproval"]
            )
        )
    if data.get("UseBedrockModels") is not None:
        import capo_quicksight.types.capability_state

        out["use_bedrock_models"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBedrockModels"]
            )
        )
    if data.get("PerformFlowUiTask") is not None:
        import capo_quicksight.types.capability_state

        out["perform_flow_ui_task"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PerformFlowUiTask"]
            )
        )
    if data.get("ApproveFlowShareRequests") is not None:
        import capo_quicksight.types.capability_state

        out["approve_flow_share_requests"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ApproveFlowShareRequests"]
            )
        )
    if data.get("UseAgentWebSearch") is not None:
        import capo_quicksight.types.capability_state

        out["use_agent_web_search"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAgentWebSearch"]
            )
        )
    if data.get("KnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["KnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateKnowledgeBases") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_knowledge_bases"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateKnowledgeBases"]
            )
        )
    if data.get("ShareKnowledgeBases") is not None:
        import capo_quicksight.types.capability_state

        out["share_knowledge_bases"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareKnowledgeBases"]
            )
        )
    if data.get("SharePointKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_point_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePointKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateSharePointKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_share_point_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSharePointKnowledgeBase"]
            )
        )
    if data.get("ShareSharePointKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_share_point_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSharePointKnowledgeBase"]
            )
        )
    if data.get("UseSharePointKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_share_point_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSharePointKnowledgeBase"]
            )
        )
    if data.get("GoogleDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["google_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleDriveKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateGoogleDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleDriveKnowledgeBase"]
            )
        )
    if data.get("ShareGoogleDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleDriveKnowledgeBase"]
            )
        )
    if data.get("UseGoogleDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleDriveKnowledgeBase"]
            )
        )
    if data.get("WebCrawlerKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["web_crawler_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["WebCrawlerKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateWebCrawlerKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_web_crawler_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateWebCrawlerKnowledgeBase"]
            )
        )
    if data.get("ShareWebCrawlerKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_web_crawler_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareWebCrawlerKnowledgeBase"]
            )
        )
    if data.get("UseWebCrawlerKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_web_crawler_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseWebCrawlerKnowledgeBase"]
            )
        )
    if data.get("S3KnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["s3_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["S3KnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateS3KnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_s3_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateS3KnowledgeBase"]
            )
        )
    if data.get("ShareS3KnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_s3_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareS3KnowledgeBase"]
            )
        )
    if data.get("UseS3KnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_s3_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseS3KnowledgeBase"]
            )
        )
    if data.get("ConfluenceKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["confluence_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ConfluenceKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateConfluenceKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_confluence_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateConfluenceKnowledgeBase"]
            )
        )
    if data.get("ShareConfluenceKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_confluence_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareConfluenceKnowledgeBase"]
            )
        )
    if data.get("UseConfluenceKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_confluence_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseConfluenceKnowledgeBase"]
            )
        )
    if data.get("OneDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["one_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["OneDriveKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateOneDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_one_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateOneDriveKnowledgeBase"]
            )
        )
    if data.get("ShareOneDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_one_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareOneDriveKnowledgeBase"]
            )
        )
    if data.get("UseOneDriveKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_one_drive_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseOneDriveKnowledgeBase"]
            )
        )
    if data.get("QBusinessKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["q_business_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["QBusinessKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateQBusinessKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_q_business_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateQBusinessKnowledgeBase"]
            )
        )
    if data.get("ShareQBusinessKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_q_business_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareQBusinessKnowledgeBase"]
            )
        )
    if data.get("UseQBusinessKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_q_business_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseQBusinessKnowledgeBase"]
            )
        )
    if data.get("BedrockManagedKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["bedrock_managed_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["BedrockManagedKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateBedrockManagedKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_bedrock_managed_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateBedrockManagedKnowledgeBase"]
            )
        )
    if data.get("ShareBedrockManagedKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_bedrock_managed_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareBedrockManagedKnowledgeBase"]
            )
        )
    if data.get("UseBedrockManagedKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_bedrock_managed_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBedrockManagedKnowledgeBase"]
            )
        )
    if data.get("BoxKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["box_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["BoxKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateBoxKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_box_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateBoxKnowledgeBase"]
            )
        )
    if data.get("ShareBoxKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_box_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareBoxKnowledgeBase"]
            )
        )
    if data.get("UseBoxKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_box_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBoxKnowledgeBase"]
            )
        )
    if data.get("IDCKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["idc_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["IDCKnowledgeBase"]
            )
        )
    if data.get("CreateAndUpdateIDCKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_idc_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateIDCKnowledgeBase"]
            )
        )
    if data.get("ShareIDCKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["share_idc_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareIDCKnowledgeBase"]
            )
        )
    if data.get("UseIDCKnowledgeBase") is not None:
        import capo_quicksight.types.capability_state

        out["use_idc_knowledge_base"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseIDCKnowledgeBase"]
            )
        )
    if data.get("Action") is not None:
        import capo_quicksight.types.capability_state

        out["action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Action"]
        )
    if data.get("GenericHTTPAction") is not None:
        import capo_quicksight.types.capability_state

        out["generic_http_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GenericHTTPAction"]
            )
        )
    if data.get("CreateAndUpdateGenericHTTPAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_generic_http_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGenericHTTPAction"]
            )
        )
    if data.get("ShareGenericHTTPAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_generic_http_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGenericHTTPAction"]
            )
        )
    if data.get("UseGenericHTTPAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_generic_http_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGenericHTTPAction"]
            )
        )
    if data.get("AsanaAction") is not None:
        import capo_quicksight.types.capability_state

        out["asana_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["AsanaAction"]
        )
    if data.get("CreateAndUpdateAsanaAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_asana_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAsanaAction"]
            )
        )
    if data.get("ShareAsanaAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_asana_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAsanaAction"]
            )
        )
    if data.get("UseAsanaAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_asana_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAsanaAction"]
            )
        )
    if data.get("SlackAction") is not None:
        import capo_quicksight.types.capability_state

        out["slack_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["SlackAction"]
        )
    if data.get("CreateAndUpdateSlackAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_slack_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSlackAction"]
            )
        )
    if data.get("ShareSlackAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_slack_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSlackAction"]
            )
        )
    if data.get("UseSlackAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_slack_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSlackAction"]
            )
        )
    if data.get("ServiceNowAction") is not None:
        import capo_quicksight.types.capability_state

        out["service_now_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ServiceNowAction"]
            )
        )
    if data.get("CreateAndUpdateServiceNowAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_service_now_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateServiceNowAction"]
            )
        )
    if data.get("ShareServiceNowAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_service_now_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareServiceNowAction"]
            )
        )
    if data.get("UseServiceNowAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_service_now_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseServiceNowAction"]
            )
        )
    if data.get("SalesforceAction") is not None:
        import capo_quicksight.types.capability_state

        out["salesforce_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SalesforceAction"]
            )
        )
    if data.get("CreateAndUpdateSalesforceAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_salesforce_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSalesforceAction"]
            )
        )
    if data.get("ShareSalesforceAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_salesforce_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSalesforceAction"]
            )
        )
    if data.get("UseSalesforceAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_salesforce_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSalesforceAction"]
            )
        )
    if data.get("MSExchangeAction") is not None:
        import capo_quicksight.types.capability_state

        out["ms_exchange_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MSExchangeAction"]
            )
        )
    if data.get("CreateAndUpdateMSExchangeAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_ms_exchange_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateMSExchangeAction"]
            )
        )
    if data.get("ShareMSExchangeAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_ms_exchange_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMSExchangeAction"]
            )
        )
    if data.get("UseMSExchangeAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_ms_exchange_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseMSExchangeAction"]
            )
        )
    if data.get("PagerDutyAction") is not None:
        import capo_quicksight.types.capability_state

        out["pager_duty_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PagerDutyAction"]
            )
        )
    if data.get("CreateAndUpdatePagerDutyAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_pager_duty_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdatePagerDutyAction"]
            )
        )
    if data.get("SharePagerDutyAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_pager_duty_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePagerDutyAction"]
            )
        )
    if data.get("UsePagerDutyAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_pager_duty_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UsePagerDutyAction"]
            )
        )
    if data.get("JiraAction") is not None:
        import capo_quicksight.types.capability_state

        out["jira_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["JiraAction"]
        )
    if data.get("CreateAndUpdateJiraAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_jira_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateJiraAction"]
            )
        )
    if data.get("ShareJiraAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_jira_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareJiraAction"]
            )
        )
    if data.get("UseJiraAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_jira_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseJiraAction"]
            )
        )
    if data.get("ConfluenceAction") is not None:
        import capo_quicksight.types.capability_state

        out["confluence_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ConfluenceAction"]
            )
        )
    if data.get("CreateAndUpdateConfluenceAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_confluence_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateConfluenceAction"]
            )
        )
    if data.get("ShareConfluenceAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_confluence_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareConfluenceAction"]
            )
        )
    if data.get("UseConfluenceAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_confluence_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseConfluenceAction"]
            )
        )
    if data.get("OneDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["one_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["OneDriveAction"]
            )
        )
    if data.get("CreateAndUpdateOneDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_one_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateOneDriveAction"]
            )
        )
    if data.get("ShareOneDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_one_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareOneDriveAction"]
            )
        )
    if data.get("UseOneDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_one_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseOneDriveAction"]
            )
        )
    if data.get("SharePointAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_point_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePointAction"]
            )
        )
    if data.get("CreateAndUpdateSharePointAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_share_point_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSharePointAction"]
            )
        )
    if data.get("ShareSharePointAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_share_point_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSharePointAction"]
            )
        )
    if data.get("UseSharePointAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_share_point_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSharePointAction"]
            )
        )
    if data.get("MSTeamsAction") is not None:
        import capo_quicksight.types.capability_state

        out["ms_teams_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MSTeamsAction"]
            )
        )
    if data.get("CreateAndUpdateMSTeamsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_ms_teams_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateMSTeamsAction"]
            )
        )
    if data.get("ShareMSTeamsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_ms_teams_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMSTeamsAction"]
            )
        )
    if data.get("UseMSTeamsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_ms_teams_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseMSTeamsAction"]
            )
        )
    if data.get("GoogleCalendarAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_calendar_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleCalendarAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleCalendarAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_calendar_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleCalendarAction"]
            )
        )
    if data.get("ShareGoogleCalendarAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_calendar_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleCalendarAction"]
            )
        )
    if data.get("UseGoogleCalendarAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_calendar_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleCalendarAction"]
            )
        )
    if data.get("ZendeskAction") is not None:
        import capo_quicksight.types.capability_state

        out["zendesk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ZendeskAction"]
            )
        )
    if data.get("CreateAndUpdateZendeskAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_zendesk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateZendeskAction"]
            )
        )
    if data.get("ShareZendeskAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_zendesk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareZendeskAction"]
            )
        )
    if data.get("UseZendeskAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_zendesk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseZendeskAction"]
            )
        )
    if data.get("SmartsheetAction") is not None:
        import capo_quicksight.types.capability_state

        out["smartsheet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SmartsheetAction"]
            )
        )
    if data.get("CreateAndUpdateSmartsheetAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_smartsheet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSmartsheetAction"]
            )
        )
    if data.get("ShareSmartsheetAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_smartsheet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSmartsheetAction"]
            )
        )
    if data.get("UseSmartsheetAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_smartsheet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSmartsheetAction"]
            )
        )
    if data.get("SAPBusinessPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["sap_business_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SAPBusinessPartnerAction"]
            )
        )
    if data.get("CreateAndUpdateSAPBusinessPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sap_business_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSAPBusinessPartnerAction"]
            )
        )
    if data.get("ShareSAPBusinessPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sap_business_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSAPBusinessPartnerAction"]
            )
        )
    if data.get("UseSAPBusinessPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sap_business_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSAPBusinessPartnerAction"]
            )
        )
    if data.get("SAPProductMasterDataAction") is not None:
        import capo_quicksight.types.capability_state

        out["sap_product_master_data_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SAPProductMasterDataAction"]
            )
        )
    if data.get("CreateAndUpdateSAPProductMasterDataAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sap_product_master_data_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSAPProductMasterDataAction"]
            )
        )
    if data.get("ShareSAPProductMasterDataAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sap_product_master_data_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSAPProductMasterDataAction"]
            )
        )
    if data.get("UseSAPProductMasterDataAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sap_product_master_data_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSAPProductMasterDataAction"]
            )
        )
    if data.get("SAPPhysicalInventoryAction") is not None:
        import capo_quicksight.types.capability_state

        out["sap_physical_inventory_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SAPPhysicalInventoryAction"]
            )
        )
    if data.get("CreateAndUpdateSAPPhysicalInventoryAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sap_physical_inventory_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSAPPhysicalInventoryAction"]
            )
        )
    if data.get("ShareSAPPhysicalInventoryAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sap_physical_inventory_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSAPPhysicalInventoryAction"]
            )
        )
    if data.get("UseSAPPhysicalInventoryAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sap_physical_inventory_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSAPPhysicalInventoryAction"]
            )
        )
    if data.get("SAPBillOfMaterialAction") is not None:
        import capo_quicksight.types.capability_state

        out["sap_bill_of_material_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SAPBillOfMaterialAction"]
            )
        )
    if data.get("CreateAndUpdateSAPBillOfMaterialAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sap_bill_of_material_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSAPBillOfMaterialAction"]
            )
        )
    if data.get("ShareSAPBillOfMaterialAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sap_bill_of_material_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSAPBillOfMaterialAction"]
            )
        )
    if data.get("UseSAPBillOfMaterialAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sap_bill_of_material_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSAPBillOfMaterialAction"]
            )
        )
    if data.get("SAPMaterialStockAction") is not None:
        import capo_quicksight.types.capability_state

        out["sap_material_stock_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SAPMaterialStockAction"]
            )
        )
    if data.get("CreateAndUpdateSAPMaterialStockAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sap_material_stock_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSAPMaterialStockAction"]
            )
        )
    if data.get("ShareSAPMaterialStockAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sap_material_stock_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSAPMaterialStockAction"]
            )
        )
    if data.get("UseSAPMaterialStockAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sap_material_stock_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSAPMaterialStockAction"]
            )
        )
    if data.get("FactSetAction") is not None:
        import capo_quicksight.types.capability_state

        out["fact_set_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["FactSetAction"]
            )
        )
    if data.get("CreateAndUpdateFactSetAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_fact_set_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateFactSetAction"]
            )
        )
    if data.get("ShareFactSetAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_fact_set_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareFactSetAction"]
            )
        )
    if data.get("UseFactSetAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_fact_set_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseFactSetAction"]
            )
        )
    if data.get("AmazonSThreeAction") is not None:
        import capo_quicksight.types.capability_state

        out["amazon_s_three_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AmazonSThreeAction"]
            )
        )
    if data.get("CreateAndUpdateAmazonSThreeAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_amazon_s_three_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAmazonSThreeAction"]
            )
        )
    if data.get("ShareAmazonSThreeAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_amazon_s_three_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAmazonSThreeAction"]
            )
        )
    if data.get("UseAmazonSThreeAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_amazon_s_three_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAmazonSThreeAction"]
            )
        )
    if data.get("TextractAction") is not None:
        import capo_quicksight.types.capability_state

        out["textract_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TextractAction"]
            )
        )
    if data.get("CreateAndUpdateTextractAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_textract_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateTextractAction"]
            )
        )
    if data.get("ShareTextractAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_textract_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareTextractAction"]
            )
        )
    if data.get("UseTextractAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_textract_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseTextractAction"]
            )
        )
    if data.get("ComprehendAction") is not None:
        import capo_quicksight.types.capability_state

        out["comprehend_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ComprehendAction"]
            )
        )
    if data.get("CreateAndUpdateComprehendAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_comprehend_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateComprehendAction"]
            )
        )
    if data.get("ShareComprehendAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_comprehend_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareComprehendAction"]
            )
        )
    if data.get("UseComprehendAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_comprehend_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseComprehendAction"]
            )
        )
    if data.get("ComprehendMedicalAction") is not None:
        import capo_quicksight.types.capability_state

        out["comprehend_medical_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ComprehendMedicalAction"]
            )
        )
    if data.get("CreateAndUpdateComprehendMedicalAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_comprehend_medical_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateComprehendMedicalAction"]
            )
        )
    if data.get("ShareComprehendMedicalAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_comprehend_medical_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareComprehendMedicalAction"]
            )
        )
    if data.get("UseComprehendMedicalAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_comprehend_medical_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseComprehendMedicalAction"]
            )
        )
    if data.get("AmazonBedrockARSAction") is not None:
        import capo_quicksight.types.capability_state

        out["amazon_bedrock_ars_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AmazonBedrockARSAction"]
            )
        )
    if data.get("CreateAndUpdateAmazonBedrockARSAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_amazon_bedrock_ars_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAmazonBedrockARSAction"]
            )
        )
    if data.get("ShareAmazonBedrockARSAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_amazon_bedrock_ars_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAmazonBedrockARSAction"]
            )
        )
    if data.get("UseAmazonBedrockARSAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_amazon_bedrock_ars_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAmazonBedrockARSAction"]
            )
        )
    if data.get("AmazonBedrockFSAction") is not None:
        import capo_quicksight.types.capability_state

        out["amazon_bedrock_fs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AmazonBedrockFSAction"]
            )
        )
    if data.get("CreateAndUpdateAmazonBedrockFSAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_amazon_bedrock_fs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAmazonBedrockFSAction"]
            )
        )
    if data.get("ShareAmazonBedrockFSAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_amazon_bedrock_fs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAmazonBedrockFSAction"]
            )
        )
    if data.get("UseAmazonBedrockFSAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_amazon_bedrock_fs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAmazonBedrockFSAction"]
            )
        )
    if data.get("AmazonBedrockKRSAction") is not None:
        import capo_quicksight.types.capability_state

        out["amazon_bedrock_krs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AmazonBedrockKRSAction"]
            )
        )
    if data.get("CreateAndUpdateAmazonBedrockKRSAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_amazon_bedrock_krs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAmazonBedrockKRSAction"]
            )
        )
    if data.get("ShareAmazonBedrockKRSAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_amazon_bedrock_krs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAmazonBedrockKRSAction"]
            )
        )
    if data.get("UseAmazonBedrockKRSAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_amazon_bedrock_krs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAmazonBedrockKRSAction"]
            )
        )
    if data.get("MCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["mcp_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["MCPAction"]
        )
    if data.get("CreateAndUpdateMCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_mcp_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateMCPAction"]
            )
        )
    if data.get("ShareMCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_mcp_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMCPAction"]
            )
        )
    if data.get("UseMCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_mcp_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseMCPAction"]
            )
        )
    if data.get("LocalMCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["local_mcp_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["LocalMCPAction"]
            )
        )
    if data.get("CreateAndUpdateLocalMCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_local_mcp_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateLocalMCPAction"]
            )
        )
    if data.get("UseLocalMCPAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_local_mcp_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseLocalMCPAction"]
            )
        )
    if data.get("OpenAPIAction") is not None:
        import capo_quicksight.types.capability_state

        out["open_api_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["OpenAPIAction"]
            )
        )
    if data.get("CreateAndUpdateOpenAPIAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_open_api_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateOpenAPIAction"]
            )
        )
    if data.get("ShareOpenAPIAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_open_api_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareOpenAPIAction"]
            )
        )
    if data.get("UseOpenAPIAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_open_api_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseOpenAPIAction"]
            )
        )
    if data.get("SandPGMIAction") is not None:
        import capo_quicksight.types.capability_state

        out["sand_pgmi_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SandPGMIAction"]
            )
        )
    if data.get("CreateAndUpdateSandPGMIAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sand_pgmi_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSandPGMIAction"]
            )
        )
    if data.get("ShareSandPGMIAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sand_pgmi_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSandPGMIAction"]
            )
        )
    if data.get("UseSandPGMIAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sand_pgmi_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSandPGMIAction"]
            )
        )
    if data.get("SandPGlobalEnergyAction") is not None:
        import capo_quicksight.types.capability_state

        out["sand_p_global_energy_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SandPGlobalEnergyAction"]
            )
        )
    if data.get("CreateAndUpdateSandPGlobalEnergyAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_sand_p_global_energy_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSandPGlobalEnergyAction"]
            )
        )
    if data.get("ShareSandPGlobalEnergyAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_sand_p_global_energy_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSandPGlobalEnergyAction"]
            )
        )
    if data.get("UseSandPGlobalEnergyAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_sand_p_global_energy_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSandPGlobalEnergyAction"]
            )
        )
    if data.get("BambooHRAction") is not None:
        import capo_quicksight.types.capability_state

        out["bamboo_hr_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["BambooHRAction"]
            )
        )
    if data.get("CreateAndUpdateBambooHRAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_bamboo_hr_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateBambooHRAction"]
            )
        )
    if data.get("ShareBambooHRAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_bamboo_hr_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareBambooHRAction"]
            )
        )
    if data.get("UseBambooHRAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_bamboo_hr_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBambooHRAction"]
            )
        )
    if data.get("BoxAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["box_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["BoxAgentAction"]
            )
        )
    if data.get("CreateAndUpdateBoxAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_box_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateBoxAgentAction"]
            )
        )
    if data.get("ShareBoxAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_box_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareBoxAgentAction"]
            )
        )
    if data.get("UseBoxAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_box_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBoxAgentAction"]
            )
        )
    if data.get("CanvaAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["canva_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CanvaAgentAction"]
            )
        )
    if data.get("CreateAndUpdateCanvaAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_canva_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateCanvaAgentAction"]
            )
        )
    if data.get("ShareCanvaAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_canva_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareCanvaAgentAction"]
            )
        )
    if data.get("UseCanvaAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_canva_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseCanvaAgentAction"]
            )
        )
    if data.get("GithubAction") is not None:
        import capo_quicksight.types.capability_state

        out["github_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["GithubAction"]
        )
    if data.get("CreateAndUpdateGithubAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_github_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGithubAction"]
            )
        )
    if data.get("ShareGithubAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_github_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGithubAction"]
            )
        )
    if data.get("UseGithubAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_github_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGithubAction"]
            )
        )
    if data.get("NotionAction") is not None:
        import capo_quicksight.types.capability_state

        out["notion_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["NotionAction"]
        )
    if data.get("CreateAndUpdateNotionAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_notion_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateNotionAction"]
            )
        )
    if data.get("ShareNotionAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_notion_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareNotionAction"]
            )
        )
    if data.get("UseNotionAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_notion_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseNotionAction"]
            )
        )
    if data.get("LinearAction") is not None:
        import capo_quicksight.types.capability_state

        out["linear_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["LinearAction"]
        )
    if data.get("CreateAndUpdateLinearAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_linear_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateLinearAction"]
            )
        )
    if data.get("ShareLinearAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_linear_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareLinearAction"]
            )
        )
    if data.get("UseLinearAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_linear_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseLinearAction"]
            )
        )
    if data.get("HuggingFaceAction") is not None:
        import capo_quicksight.types.capability_state

        out["hugging_face_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["HuggingFaceAction"]
            )
        )
    if data.get("CreateAndUpdateHuggingFaceAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_hugging_face_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateHuggingFaceAction"]
            )
        )
    if data.get("ShareHuggingFaceAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_hugging_face_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareHuggingFaceAction"]
            )
        )
    if data.get("UseHuggingFaceAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_hugging_face_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseHuggingFaceAction"]
            )
        )
    if data.get("MondayAction") is not None:
        import capo_quicksight.types.capability_state

        out["monday_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["MondayAction"]
        )
    if data.get("CreateAndUpdateMondayAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_monday_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateMondayAction"]
            )
        )
    if data.get("ShareMondayAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_monday_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMondayAction"]
            )
        )
    if data.get("UseMondayAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_monday_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseMondayAction"]
            )
        )
    if data.get("HubspotAction") is not None:
        import capo_quicksight.types.capability_state

        out["hubspot_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["HubspotAction"]
            )
        )
    if data.get("CreateAndUpdateHubspotAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_hubspot_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateHubspotAction"]
            )
        )
    if data.get("ShareHubspotAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_hubspot_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareHubspotAction"]
            )
        )
    if data.get("UseHubspotAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_hubspot_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseHubspotAction"]
            )
        )
    if data.get("IntercomAction") is not None:
        import capo_quicksight.types.capability_state

        out["intercom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["IntercomAction"]
            )
        )
    if data.get("CreateAndUpdateIntercomAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_intercom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateIntercomAction"]
            )
        )
    if data.get("ShareIntercomAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_intercom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareIntercomAction"]
            )
        )
    if data.get("UseIntercomAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_intercom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseIntercomAction"]
            )
        )
    if data.get("NewRelicAction") is not None:
        import capo_quicksight.types.capability_state

        out["new_relic_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["NewRelicAction"]
            )
        )
    if data.get("CreateAndUpdateNewRelicAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_new_relic_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateNewRelicAction"]
            )
        )
    if data.get("ShareNewRelicAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_new_relic_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareNewRelicAction"]
            )
        )
    if data.get("UseNewRelicAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_new_relic_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseNewRelicAction"]
            )
        )
    if data.get("PagerDutyAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["pager_duty_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PagerDutyAgentAction"]
            )
        )
    if data.get("CreateAndUpdatePagerDutyAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_pager_duty_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdatePagerDutyAgentAction"]
            )
        )
    if data.get("SharePagerDutyAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_pager_duty_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePagerDutyAgentAction"]
            )
        )
    if data.get("UsePagerDutyAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_pager_duty_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UsePagerDutyAgentAction"]
            )
        )
    if data.get("VisierAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["visier_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["VisierAgentAction"]
            )
        )
    if data.get("CreateAndUpdateVisierAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_visier_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateVisierAgentAction"]
            )
        )
    if data.get("ShareVisierAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_visier_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareVisierAgentAction"]
            )
        )
    if data.get("UseVisierAgentAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_visier_agent_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseVisierAgentAction"]
            )
        )
    if data.get("ZoomAction") is not None:
        import capo_quicksight.types.capability_state

        out["zoom_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ZoomAction"]
        )
    if data.get("CreateAndUpdateZoomAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_zoom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateZoomAction"]
            )
        )
    if data.get("ShareZoomAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_zoom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareZoomAction"]
            )
        )
    if data.get("UseZoomAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_zoom_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseZoomAction"]
            )
        )
    if data.get("SnowFlakeAction") is not None:
        import capo_quicksight.types.capability_state

        out["snow_flake_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SnowFlakeAction"]
            )
        )
    if data.get("CreateAndUpdateSnowFlakeAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_snow_flake_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateSnowFlakeAction"]
            )
        )
    if data.get("ShareSnowFlakeAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_snow_flake_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSnowFlakeAction"]
            )
        )
    if data.get("UseSnowFlakeAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_snow_flake_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSnowFlakeAction"]
            )
        )
    if data.get("ZapierAction") is not None:
        import capo_quicksight.types.capability_state

        out["zapier_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ZapierAction"]
        )
    if data.get("CreateAndUpdateZapierAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_zapier_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateZapierAction"]
            )
        )
    if data.get("ShareZapierAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_zapier_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareZapierAction"]
            )
        )
    if data.get("UseZapierAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_zapier_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseZapierAction"]
            )
        )
    if data.get("AirtableAction") is not None:
        import capo_quicksight.types.capability_state

        out["airtable_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AirtableAction"]
            )
        )
    if data.get("CreateAndUpdateAirtableAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_airtable_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAirtableAction"]
            )
        )
    if data.get("ShareAirtableAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_airtable_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAirtableAction"]
            )
        )
    if data.get("UseAirtableAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_airtable_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAirtableAction"]
            )
        )
    if data.get("DropboxAction") is not None:
        import capo_quicksight.types.capability_state

        out["dropbox_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DropboxAction"]
            )
        )
    if data.get("CreateAndUpdateDropboxAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_dropbox_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateDropboxAction"]
            )
        )
    if data.get("ShareDropboxAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_dropbox_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDropboxAction"]
            )
        )
    if data.get("UseDropboxAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_dropbox_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseDropboxAction"]
            )
        )
    if data.get("GmailAction") is not None:
        import capo_quicksight.types.capability_state

        out["gmail_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["GmailAction"]
        )
    if data.get("CreateAndUpdateGmailAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_gmail_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGmailAction"]
            )
        )
    if data.get("ShareGmailAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_gmail_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGmailAction"]
            )
        )
    if data.get("UseGmailAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_gmail_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGmailAction"]
            )
        )
    if data.get("GoogleAnalyticsAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_analytics_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleAnalyticsAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleAnalyticsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_analytics_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleAnalyticsAction"]
            )
        )
    if data.get("ShareGoogleAnalyticsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_analytics_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleAnalyticsAction"]
            )
        )
    if data.get("UseGoogleAnalyticsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_analytics_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleAnalyticsAction"]
            )
        )
    if data.get("GoogleDocsAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_docs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleDocsAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleDocsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_docs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleDocsAction"]
            )
        )
    if data.get("ShareGoogleDocsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_docs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleDocsAction"]
            )
        )
    if data.get("UseGoogleDocsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_docs_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleDocsAction"]
            )
        )
    if data.get("GoogleDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleDriveAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleDriveAction"]
            )
        )
    if data.get("ShareGoogleDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleDriveAction"]
            )
        )
    if data.get("UseGoogleDriveAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_drive_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleDriveAction"]
            )
        )
    if data.get("GoogleMeetAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_meet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleMeetAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleMeetAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_meet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleMeetAction"]
            )
        )
    if data.get("ShareGoogleMeetAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_meet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleMeetAction"]
            )
        )
    if data.get("UseGoogleMeetAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_meet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleMeetAction"]
            )
        )
    if data.get("GoogleSheetsAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_sheets_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleSheetsAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleSheetsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_sheets_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleSheetsAction"]
            )
        )
    if data.get("ShareGoogleSheetsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_sheets_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleSheetsAction"]
            )
        )
    if data.get("UseGoogleSheetsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_sheets_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleSheetsAction"]
            )
        )
    if data.get("GoogleSlidesAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_slides_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleSlidesAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleSlidesAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_slides_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleSlidesAction"]
            )
        )
    if data.get("ShareGoogleSlidesAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_slides_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleSlidesAction"]
            )
        )
    if data.get("UseGoogleSlidesAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_slides_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleSlidesAction"]
            )
        )
    if data.get("QuickBooksAction") is not None:
        import capo_quicksight.types.capability_state

        out["quick_books_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["QuickBooksAction"]
            )
        )
    if data.get("CreateAndUpdateQuickBooksAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_quick_books_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateQuickBooksAction"]
            )
        )
    if data.get("ShareQuickBooksAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_quick_books_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareQuickBooksAction"]
            )
        )
    if data.get("UseQuickBooksAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_quick_books_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseQuickBooksAction"]
            )
        )
    if data.get("FigmaAction") is not None:
        import capo_quicksight.types.capability_state

        out["figma_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["FigmaAction"]
        )
    if data.get("CreateAndUpdateFigmaAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_figma_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateFigmaAction"]
            )
        )
    if data.get("ShareFigmaAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_figma_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareFigmaAction"]
            )
        )
    if data.get("UseFigmaAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_figma_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseFigmaAction"]
            )
        )
    if data.get("WhatsAppAction") is not None:
        import capo_quicksight.types.capability_state

        out["whats_app_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["WhatsAppAction"]
            )
        )
    if data.get("CreateAndUpdateWhatsAppAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_whats_app_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateWhatsAppAction"]
            )
        )
    if data.get("ShareWhatsAppAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_whats_app_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareWhatsAppAction"]
            )
        )
    if data.get("UseWhatsAppAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_whats_app_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseWhatsAppAction"]
            )
        )
    if data.get("GoogleChatAction") is not None:
        import capo_quicksight.types.capability_state

        out["google_chat_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleChatAction"]
            )
        )
    if data.get("CreateAndUpdateGoogleChatAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_google_chat_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGoogleChatAction"]
            )
        )
    if data.get("ShareGoogleChatAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_chat_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleChatAction"]
            )
        )
    if data.get("UseGoogleChatAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_google_chat_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGoogleChatAction"]
            )
        )
    if data.get("OneNoteAction") is not None:
        import capo_quicksight.types.capability_state

        out["one_note_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["OneNoteAction"]
            )
        )
    if data.get("CreateAndUpdateOneNoteAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_one_note_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateOneNoteAction"]
            )
        )
    if data.get("ShareOneNoteAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_one_note_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareOneNoteAction"]
            )
        )
    if data.get("UseOneNoteAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_one_note_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseOneNoteAction"]
            )
        )
    if data.get("ShopifyAction") is not None:
        import capo_quicksight.types.capability_state

        out["shopify_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShopifyAction"]
            )
        )
    if data.get("CreateAndUpdateShopifyAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_shopify_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateShopifyAction"]
            )
        )
    if data.get("ShareShopifyAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_shopify_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareShopifyAction"]
            )
        )
    if data.get("UseShopifyAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_shopify_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseShopifyAction"]
            )
        )
    if data.get("AdobeAction") is not None:
        import capo_quicksight.types.capability_state

        out["adobe_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["AdobeAction"]
        )
    if data.get("CreateAndUpdateAdobeAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_adobe_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAdobeAction"]
            )
        )
    if data.get("ShareAdobeAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_adobe_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAdobeAction"]
            )
        )
    if data.get("UseAdobeAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_adobe_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAdobeAction"]
            )
        )
    if data.get("CiscoWebexVidcastAction") is not None:
        import capo_quicksight.types.capability_state

        out["cisco_webex_vidcast_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CiscoWebexVidcastAction"]
            )
        )
    if data.get("CreateAndUpdateCiscoWebexVidcastAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_cisco_webex_vidcast_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateCiscoWebexVidcastAction"]
            )
        )
    if data.get("ShareCiscoWebexVidcastAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_cisco_webex_vidcast_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareCiscoWebexVidcastAction"]
            )
        )
    if data.get("UseCiscoWebexVidcastAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_cisco_webex_vidcast_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseCiscoWebexVidcastAction"]
            )
        )
    if data.get("CiscoWebexMeetingsAction") is not None:
        import capo_quicksight.types.capability_state

        out["cisco_webex_meetings_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CiscoWebexMeetingsAction"]
            )
        )
    if data.get("CreateAndUpdateCiscoWebexMeetingsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_cisco_webex_meetings_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateCiscoWebexMeetingsAction"]
            )
        )
    if data.get("ShareCiscoWebexMeetingsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_cisco_webex_meetings_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareCiscoWebexMeetingsAction"]
            )
        )
    if data.get("UseCiscoWebexMeetingsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_cisco_webex_meetings_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseCiscoWebexMeetingsAction"]
            )
        )
    if data.get("DunAndBradstreetAction") is not None:
        import capo_quicksight.types.capability_state

        out["dun_and_bradstreet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DunAndBradstreetAction"]
            )
        )
    if data.get("CreateAndUpdateDunAndBradstreetAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_dun_and_bradstreet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateDunAndBradstreetAction"]
            )
        )
    if data.get("ShareDunAndBradstreetAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_dun_and_bradstreet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDunAndBradstreetAction"]
            )
        )
    if data.get("UseDunAndBradstreetAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_dun_and_bradstreet_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseDunAndBradstreetAction"]
            )
        )
    if data.get("HGInsightsAction") is not None:
        import capo_quicksight.types.capability_state

        out["hg_insights_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["HGInsightsAction"]
            )
        )
    if data.get("CreateAndUpdateHGInsightsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_hg_insights_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateHGInsightsAction"]
            )
        )
    if data.get("ShareHGInsightsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_hg_insights_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareHGInsightsAction"]
            )
        )
    if data.get("UseHGInsightsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_hg_insights_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseHGInsightsAction"]
            )
        )
    if data.get("ZoomInfoAction") is not None:
        import capo_quicksight.types.capability_state

        out["zoom_info_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ZoomInfoAction"]
            )
        )
    if data.get("CreateAndUpdateZoomInfoAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_zoom_info_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateZoomInfoAction"]
            )
        )
    if data.get("ShareZoomInfoAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_zoom_info_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareZoomInfoAction"]
            )
        )
    if data.get("UseZoomInfoAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_zoom_info_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseZoomInfoAction"]
            )
        )
    if data.get("MoodysAction") is not None:
        import capo_quicksight.types.capability_state

        out["moodys_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["MoodysAction"]
        )
    if data.get("CreateAndUpdateMoodysAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_moodys_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateMoodysAction"]
            )
        )
    if data.get("ShareMoodysAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_moodys_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMoodysAction"]
            )
        )
    if data.get("UseMoodysAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_moodys_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseMoodysAction"]
            )
        )
    if data.get("BeeAction") is not None:
        import capo_quicksight.types.capability_state

        out["bee_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["BeeAction"]
        )
    if data.get("CreateAndUpdateBeeAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_bee_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateBeeAction"]
            )
        )
    if data.get("ShareBeeAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_bee_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareBeeAction"]
            )
        )
    if data.get("UseBeeAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_bee_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBeeAction"]
            )
        )
    if data.get("GongAction") is not None:
        import capo_quicksight.types.capability_state

        out["gong_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["GongAction"]
        )
    if data.get("CreateAndUpdateGongAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_gong_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateGongAction"]
            )
        )
    if data.get("ShareGongAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_gong_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGongAction"]
            )
        )
    if data.get("UseGongAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_gong_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseGongAction"]
            )
        )
    if data.get("AmplitudeAction") is not None:
        import capo_quicksight.types.capability_state

        out["amplitude_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AmplitudeAction"]
            )
        )
    if data.get("CreateAndUpdateAmplitudeAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_amplitude_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAmplitudeAction"]
            )
        )
    if data.get("ShareAmplitudeAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_amplitude_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAmplitudeAction"]
            )
        )
    if data.get("UseAmplitudeAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_amplitude_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAmplitudeAction"]
            )
        )
    if data.get("AmazonSellingPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["amazon_selling_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AmazonSellingPartnerAction"]
            )
        )
    if data.get("CreateAndUpdateAmazonSellingPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_amazon_selling_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAmazonSellingPartnerAction"]
            )
        )
    if data.get("ShareAmazonSellingPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_amazon_selling_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAmazonSellingPartnerAction"]
            )
        )
    if data.get("UseAmazonSellingPartnerAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_amazon_selling_partner_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAmazonSellingPartnerAction"]
            )
        )
    if data.get("DocusignAction") is not None:
        import capo_quicksight.types.capability_state

        out["docusign_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DocusignAction"]
            )
        )
    if data.get("CreateAndUpdateDocusignAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_docusign_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateDocusignAction"]
            )
        )
    if data.get("ShareDocusignAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_docusign_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDocusignAction"]
            )
        )
    if data.get("UseDocusignAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_docusign_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseDocusignAction"]
            )
        )
    if data.get("EpiqAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["epiq_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["EpiqAIAction"]
            )
        )
    if data.get("CreateAndUpdateEpiqAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_epiq_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateEpiqAIAction"]
            )
        )
    if data.get("ShareEpiqAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_epiq_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareEpiqAIAction"]
            )
        )
    if data.get("UseEpiqAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_epiq_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseEpiqAIAction"]
            )
        )
    if data.get("InformaticaCatalogDiscoveryAction") is not None:
        import capo_quicksight.types.capability_state

        out["informatica_catalog_discovery_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["InformaticaCatalogDiscoveryAction"]
            )
        )
    if data.get("CreateAndUpdateInformaticaCatalogDiscoveryAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_informatica_catalog_discovery_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateInformaticaCatalogDiscoveryAction"]
            )
        )
    if data.get("ShareInformaticaCatalogDiscoveryAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_informatica_catalog_discovery_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareInformaticaCatalogDiscoveryAction"]
            )
        )
    if data.get("UseInformaticaCatalogDiscoveryAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_informatica_catalog_discovery_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseInformaticaCatalogDiscoveryAction"]
            )
        )
    if data.get("InformaticaDataExplorerAction") is not None:
        import capo_quicksight.types.capability_state

        out["informatica_data_explorer_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["InformaticaDataExplorerAction"]
            )
        )
    if data.get("CreateAndUpdateInformaticaDataExplorerAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_informatica_data_explorer_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateInformaticaDataExplorerAction"]
            )
        )
    if data.get("ShareInformaticaDataExplorerAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_informatica_data_explorer_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareInformaticaDataExplorerAction"]
            )
        )
    if data.get("UseInformaticaDataExplorerAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_informatica_data_explorer_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseInformaticaDataExplorerAction"]
            )
        )
    if data.get("NetDocumentsAction") is not None:
        import capo_quicksight.types.capability_state

        out["net_documents_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["NetDocumentsAction"]
            )
        )
    if data.get("CreateAndUpdateNetDocumentsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_net_documents_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateNetDocumentsAction"]
            )
        )
    if data.get("ShareNetDocumentsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_net_documents_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareNetDocumentsAction"]
            )
        )
    if data.get("UseNetDocumentsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_net_documents_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseNetDocumentsAction"]
            )
        )
    if data.get("VeriskAction") is not None:
        import capo_quicksight.types.capability_state

        out["verisk_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["VeriskAction"]
        )
    if data.get("CreateAndUpdateVeriskAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_verisk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateVeriskAction"]
            )
        )
    if data.get("ShareVeriskAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_verisk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareVeriskAction"]
            )
        )
    if data.get("UseVeriskAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_verisk_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseVeriskAction"]
            )
        )
    if data.get("HarveyLegalAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["harvey_legal_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["HarveyLegalAIAction"]
            )
        )
    if data.get("CreateAndUpdateHarveyLegalAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_harvey_legal_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateHarveyLegalAIAction"]
            )
        )
    if data.get("ShareHarveyLegalAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_harvey_legal_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareHarveyLegalAIAction"]
            )
        )
    if data.get("UseHarveyLegalAIAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_harvey_legal_ai_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseHarveyLegalAIAction"]
            )
        )
    if data.get("AWSEventsCentralAction") is not None:
        import capo_quicksight.types.capability_state

        out["aws_events_central_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AWSEventsCentralAction"]
            )
        )
    if data.get("CreateAndUpdateAWSEventsCentralAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_aws_events_central_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateAWSEventsCentralAction"]
            )
        )
    if data.get("ShareAWSEventsCentralAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_aws_events_central_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAWSEventsCentralAction"]
            )
        )
    if data.get("UseAWSEventsCentralAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_aws_events_central_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseAWSEventsCentralAction"]
            )
        )
    if data.get("TableauAction") is not None:
        import capo_quicksight.types.capability_state

        out["tableau_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TableauAction"]
            )
        )
    if data.get("CreateAndUpdateTableauAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_tableau_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateTableauAction"]
            )
        )
    if data.get("ShareTableauAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_tableau_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareTableauAction"]
            )
        )
    if data.get("UseTableauAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_tableau_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseTableauAction"]
            )
        )
    if data.get("ClioAction") is not None:
        import capo_quicksight.types.capability_state

        out["clio_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ClioAction"]
        )
    if data.get("CreateAndUpdateClioAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_clio_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateClioAction"]
            )
        )
    if data.get("ShareClioAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_clio_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareClioAction"]
            )
        )
    if data.get("UseClioAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_clio_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseClioAction"]
            )
        )
    if data.get("LegoraAction") is not None:
        import capo_quicksight.types.capability_state

        out["legora_action"] = capo_quicksight.types.capability_state._deserialize_json(
            data["LegoraAction"]
        )
    if data.get("CreateAndUpdateLegoraAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_legora_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateLegoraAction"]
            )
        )
    if data.get("ShareLegoraAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_legora_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareLegoraAction"]
            )
        )
    if data.get("UseLegoraAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_legora_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseLegoraAction"]
            )
        )
    if data.get("MetaAdsAction") is not None:
        import capo_quicksight.types.capability_state

        out["meta_ads_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MetaAdsAction"]
            )
        )
    if data.get("CreateAndUpdateMetaAdsAction") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_meta_ads_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateMetaAdsAction"]
            )
        )
    if data.get("ShareMetaAdsAction") is not None:
        import capo_quicksight.types.capability_state

        out["share_meta_ads_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMetaAdsAction"]
            )
        )
    if data.get("UseMetaAdsAction") is not None:
        import capo_quicksight.types.capability_state

        out["use_meta_ads_action"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseMetaAdsAction"]
            )
        )
    if data.get("Topic") is not None:
        import capo_quicksight.types.capability_state

        out["topic"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Topic"]
        )
    if data.get("EditVisualWithQ") is not None:
        import capo_quicksight.types.capability_state

        out["edit_visual_with_q"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["EditVisualWithQ"]
            )
        )
    if data.get("BuildCalculatedFieldWithQ") is not None:
        import capo_quicksight.types.capability_state

        out["build_calculated_field_with_q"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["BuildCalculatedFieldWithQ"]
            )
        )
    if data.get("CreateDashboardExecutiveSummaryWithQ") is not None:
        import capo_quicksight.types.capability_state

        out["create_dashboard_executive_summary_with_q"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDashboardExecutiveSummaryWithQ"]
            )
        )
    if data.get("Space") is not None:
        import capo_quicksight.types.capability_state

        out["space"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Space"]
        )
    if data.get("CreateSpaces") is not None:
        import capo_quicksight.types.capability_state

        out["create_spaces"] = capo_quicksight.types.capability_state._deserialize_json(
            data["CreateSpaces"]
        )
    if data.get("ShareSpaces") is not None:
        import capo_quicksight.types.capability_state

        out["share_spaces"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ShareSpaces"]
        )
    if data.get("ChatAgent") is not None:
        import capo_quicksight.types.capability_state

        out["chat_agent"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ChatAgent"]
        )
    if data.get("CreateChatAgents") is not None:
        import capo_quicksight.types.capability_state

        out["create_chat_agents"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateChatAgents"]
            )
        )
    if data.get("ShareChatAgents") is not None:
        import capo_quicksight.types.capability_state

        out["share_chat_agents"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareChatAgents"]
            )
        )
    if data.get("Research") is not None:
        import capo_quicksight.types.capability_state

        out["research"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Research"]
        )
    if data.get("SelfUpgradeUserRole") is not None:
        import capo_quicksight.types.capability_state

        out["self_upgrade_user_role"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SelfUpgradeUserRole"]
            )
        )
    if data.get("Extension") is not None:
        import capo_quicksight.types.capability_state

        out["extension"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Extension"]
        )
    if data.get("UseBrowserExtension") is not None:
        import capo_quicksight.types.capability_state

        out["use_browser_extension"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseBrowserExtension"]
            )
        )
    if data.get("UseWordAddInExtension") is not None:
        import capo_quicksight.types.capability_state

        out["use_word_add_in_extension"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseWordAddInExtension"]
            )
        )
    if data.get("UseOutlookAddInExtension") is not None:
        import capo_quicksight.types.capability_state

        out["use_outlook_add_in_extension"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseOutlookAddInExtension"]
            )
        )
    if data.get("UseExcelAddInExtension") is not None:
        import capo_quicksight.types.capability_state

        out["use_excel_add_in_extension"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseExcelAddInExtension"]
            )
        )
    if data.get("UsePowerpointAddInExtension") is not None:
        import capo_quicksight.types.capability_state

        out["use_powerpoint_add_in_extension"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UsePowerpointAddInExtension"]
            )
        )
    if data.get("ManageSharedFolders") is not None:
        import capo_quicksight.types.capability_state

        out["manage_shared_folders"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ManageSharedFolders"]
            )
        )
    if data.get("GenerateAnalyses") is not None:
        import capo_quicksight.types.capability_state

        out["generate_analyses"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GenerateAnalyses"]
            )
        )
    if data.get("Story") is not None:
        import capo_quicksight.types.capability_state

        out["story"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Story"]
        )
    if data.get("Scenario") is not None:
        import capo_quicksight.types.capability_state

        out["scenario"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Scenario"]
        )
    if data.get("Trigger") is not None:
        import capo_quicksight.types.capability_state

        out["trigger"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Trigger"]
        )
    if data.get("ScheduleTrigger") is not None:
        import capo_quicksight.types.capability_state

        out["schedule_trigger"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ScheduleTrigger"]
            )
        )
    if data.get("InboundEmailTrigger") is not None:
        import capo_quicksight.types.capability_state

        out["inbound_email_trigger"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["InboundEmailTrigger"]
            )
        )
    if data.get("QuickEventTrigger") is not None:
        import capo_quicksight.types.capability_state

        out["quick_event_trigger"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["QuickEventTrigger"]
            )
        )
    if data.get("FileDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["file_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["FileDataSource"]
            )
        )
    if data.get("CreateFileDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_file_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateFileDataSource"]
            )
        )
    if data.get("UpdateFileDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_file_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateFileDataSource"]
            )
        )
    if data.get("ShareFileDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_file_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareFileDataSource"]
            )
        )
    if data.get("S3DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["s3_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["S3DataSource"]
            )
        )
    if data.get("CreateS3DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_s3_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateS3DataSource"]
            )
        )
    if data.get("UpdateS3DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_s3_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateS3DataSource"]
            )
        )
    if data.get("ShareS3DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_s3_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareS3DataSource"]
            )
        )
    if data.get("S3AnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["s3_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["S3AnalyticsDataSource"]
            )
        )
    if data.get("CreateS3AnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_s3_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateS3AnalyticsDataSource"]
            )
        )
    if data.get("UpdateS3AnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_s3_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateS3AnalyticsDataSource"]
            )
        )
    if data.get("ShareS3AnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_s3_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareS3AnalyticsDataSource"]
            )
        )
    if data.get("S3TablesDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["s3_tables_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["S3TablesDataSource"]
            )
        )
    if data.get("CreateS3TablesDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_s3_tables_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateS3TablesDataSource"]
            )
        )
    if data.get("UpdateS3TablesDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_s3_tables_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateS3TablesDataSource"]
            )
        )
    if data.get("ShareS3TablesDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_s3_tables_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareS3TablesDataSource"]
            )
        )
    if data.get("AthenaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["athena_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AthenaDataSource"]
            )
        )
    if data.get("CreateAthenaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_athena_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAthenaDataSource"]
            )
        )
    if data.get("UpdateAthenaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_athena_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateAthenaDataSource"]
            )
        )
    if data.get("ShareAthenaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_athena_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAthenaDataSource"]
            )
        )
    if data.get("RdsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["rds_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["RdsDataSource"]
            )
        )
    if data.get("CreateRdsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_rds_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateRdsDataSource"]
            )
        )
    if data.get("UpdateRdsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_rds_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateRdsDataSource"]
            )
        )
    if data.get("ShareRdsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_rds_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareRdsDataSource"]
            )
        )
    if data.get("RedshiftAutoDiscoveredDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["redshift_auto_discovered_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["RedshiftAutoDiscoveredDataSource"]
            )
        )
    if data.get("CreateRedshiftAutoDiscoveredDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_redshift_auto_discovered_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateRedshiftAutoDiscoveredDataSource"]
            )
        )
    if data.get("UpdateRedshiftAutoDiscoveredDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_redshift_auto_discovered_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateRedshiftAutoDiscoveredDataSource"]
            )
        )
    if data.get("ShareRedshiftAutoDiscoveredDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_redshift_auto_discovered_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareRedshiftAutoDiscoveredDataSource"]
            )
        )
    if data.get("RedshiftManualDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["redshift_manual_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["RedshiftManualDataSource"]
            )
        )
    if data.get("CreateRedshiftManualDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_redshift_manual_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateRedshiftManualDataSource"]
            )
        )
    if data.get("UpdateRedshiftManualDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_redshift_manual_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateRedshiftManualDataSource"]
            )
        )
    if data.get("ShareRedshiftManualDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_redshift_manual_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareRedshiftManualDataSource"]
            )
        )
    if data.get("OpenSearchDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["open_search_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["OpenSearchDataSource"]
            )
        )
    if data.get("CreateOpenSearchDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_open_search_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateOpenSearchDataSource"]
            )
        )
    if data.get("UpdateOpenSearchDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_open_search_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateOpenSearchDataSource"]
            )
        )
    if data.get("ShareOpenSearchDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_open_search_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareOpenSearchDataSource"]
            )
        )
    if data.get("TimestreamDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["timestream_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TimestreamDataSource"]
            )
        )
    if data.get("CreateTimestreamDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_timestream_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateTimestreamDataSource"]
            )
        )
    if data.get("UpdateTimestreamDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_timestream_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateTimestreamDataSource"]
            )
        )
    if data.get("ShareTimestreamDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_timestream_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareTimestreamDataSource"]
            )
        )
    if data.get("AuroraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["aurora_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AuroraDataSource"]
            )
        )
    if data.get("CreateAuroraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_aurora_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAuroraDataSource"]
            )
        )
    if data.get("UpdateAuroraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_aurora_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateAuroraDataSource"]
            )
        )
    if data.get("ShareAuroraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_aurora_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAuroraDataSource"]
            )
        )
    if data.get("MySqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["my_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MySqlDataSource"]
            )
        )
    if data.get("CreateMySqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_my_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateMySqlDataSource"]
            )
        )
    if data.get("UpdateMySqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_my_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateMySqlDataSource"]
            )
        )
    if data.get("ShareMySqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_my_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMySqlDataSource"]
            )
        )
    if data.get("PostgreSqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["postgre_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PostgreSqlDataSource"]
            )
        )
    if data.get("CreatePostgreSqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_postgre_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreatePostgreSqlDataSource"]
            )
        )
    if data.get("UpdatePostgreSqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_postgre_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdatePostgreSqlDataSource"]
            )
        )
    if data.get("SharePostgreSqlDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_postgre_sql_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePostgreSqlDataSource"]
            )
        )
    if data.get("OracleDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["oracle_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["OracleDataSource"]
            )
        )
    if data.get("CreateOracleDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_oracle_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateOracleDataSource"]
            )
        )
    if data.get("UpdateOracleDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_oracle_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateOracleDataSource"]
            )
        )
    if data.get("ShareOracleDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_oracle_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareOracleDataSource"]
            )
        )
    if data.get("SqlServerDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["sql_server_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SqlServerDataSource"]
            )
        )
    if data.get("CreateSqlServerDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_sql_server_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSqlServerDataSource"]
            )
        )
    if data.get("UpdateSqlServerDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_sql_server_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateSqlServerDataSource"]
            )
        )
    if data.get("ShareSqlServerDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_sql_server_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSqlServerDataSource"]
            )
        )
    if data.get("MariaDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["maria_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MariaDbDataSource"]
            )
        )
    if data.get("CreateMariaDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_maria_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateMariaDbDataSource"]
            )
        )
    if data.get("UpdateMariaDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_maria_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateMariaDbDataSource"]
            )
        )
    if data.get("ShareMariaDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_maria_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMariaDbDataSource"]
            )
        )
    if data.get("SnowflakeDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["snowflake_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SnowflakeDataSource"]
            )
        )
    if data.get("CreateSnowflakeDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_snowflake_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSnowflakeDataSource"]
            )
        )
    if data.get("UpdateSnowflakeDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_snowflake_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateSnowflakeDataSource"]
            )
        )
    if data.get("ShareSnowflakeDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_snowflake_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSnowflakeDataSource"]
            )
        )
    if data.get("GoogleBigQueryDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["google_big_query_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleBigQueryDataSource"]
            )
        )
    if data.get("CreateGoogleBigQueryDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_google_big_query_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateGoogleBigQueryDataSource"]
            )
        )
    if data.get("UpdateGoogleBigQueryDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_google_big_query_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateGoogleBigQueryDataSource"]
            )
        )
    if data.get("ShareGoogleBigQueryDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_big_query_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleBigQueryDataSource"]
            )
        )
    if data.get("DatabricksDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["databricks_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DatabricksDataSource"]
            )
        )
    if data.get("CreateDatabricksDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_databricks_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDatabricksDataSource"]
            )
        )
    if data.get("UpdateDatabricksDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_databricks_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateDatabricksDataSource"]
            )
        )
    if data.get("ShareDatabricksDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_databricks_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDatabricksDataSource"]
            )
        )
    if data.get("StarburstDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["starburst_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["StarburstDataSource"]
            )
        )
    if data.get("CreateStarburstDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_starburst_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateStarburstDataSource"]
            )
        )
    if data.get("UpdateStarburstDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_starburst_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateStarburstDataSource"]
            )
        )
    if data.get("ShareStarburstDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_starburst_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareStarburstDataSource"]
            )
        )
    if data.get("TrinoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["trino_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TrinoDataSource"]
            )
        )
    if data.get("CreateTrinoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_trino_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateTrinoDataSource"]
            )
        )
    if data.get("UpdateTrinoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_trino_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateTrinoDataSource"]
            )
        )
    if data.get("ShareTrinoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_trino_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareTrinoDataSource"]
            )
        )
    if data.get("ImpalaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["impala_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ImpalaDataSource"]
            )
        )
    if data.get("CreateImpalaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_impala_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateImpalaDataSource"]
            )
        )
    if data.get("UpdateImpalaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_impala_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateImpalaDataSource"]
            )
        )
    if data.get("ShareImpalaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_impala_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareImpalaDataSource"]
            )
        )
    if data.get("TeradataDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["teradata_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TeradataDataSource"]
            )
        )
    if data.get("CreateTeradataDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_teradata_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateTeradataDataSource"]
            )
        )
    if data.get("UpdateTeradataDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_teradata_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateTeradataDataSource"]
            )
        )
    if data.get("ShareTeradataDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_teradata_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareTeradataDataSource"]
            )
        )
    if data.get("PrestoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["presto_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PrestoDataSource"]
            )
        )
    if data.get("CreatePrestoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_presto_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreatePrestoDataSource"]
            )
        )
    if data.get("UpdatePrestoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_presto_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdatePrestoDataSource"]
            )
        )
    if data.get("SharePrestoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_presto_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePrestoDataSource"]
            )
        )
    if data.get("SparkDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["spark_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SparkDataSource"]
            )
        )
    if data.get("CreateSparkDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_spark_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSparkDataSource"]
            )
        )
    if data.get("UpdateSparkDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_spark_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateSparkDataSource"]
            )
        )
    if data.get("ShareSparkDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_spark_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSparkDataSource"]
            )
        )
    if data.get("ExasolDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["exasol_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ExasolDataSource"]
            )
        )
    if data.get("CreateExasolDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_exasol_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateExasolDataSource"]
            )
        )
    if data.get("UpdateExasolDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_exasol_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateExasolDataSource"]
            )
        )
    if data.get("ShareExasolDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_exasol_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareExasolDataSource"]
            )
        )
    if data.get("Db2DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["db2_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["Db2DataSource"]
            )
        )
    if data.get("CreateDb2DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_db2_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDb2DataSource"]
            )
        )
    if data.get("UpdateDb2DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_db2_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateDb2DataSource"]
            )
        )
    if data.get("ShareDb2DataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_db2_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDb2DataSource"]
            )
        )
    if data.get("SapHanaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["sap_hana_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SapHanaDataSource"]
            )
        )
    if data.get("CreateSapHanaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_sap_hana_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSapHanaDataSource"]
            )
        )
    if data.get("UpdateSapHanaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_sap_hana_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateSapHanaDataSource"]
            )
        )
    if data.get("ShareSapHanaDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_sap_hana_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSapHanaDataSource"]
            )
        )
    if data.get("DenodoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["denodo_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DenodoDataSource"]
            )
        )
    if data.get("CreateDenodoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_denodo_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDenodoDataSource"]
            )
        )
    if data.get("UpdateDenodoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_denodo_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateDenodoDataSource"]
            )
        )
    if data.get("ShareDenodoDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_denodo_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDenodoDataSource"]
            )
        )
    if data.get("DremioDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["dremio_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DremioDataSource"]
            )
        )
    if data.get("CreateDremioDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_dremio_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDremioDataSource"]
            )
        )
    if data.get("UpdateDremioDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_dremio_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateDremioDataSource"]
            )
        )
    if data.get("ShareDremioDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_dremio_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDremioDataSource"]
            )
        )
    if data.get("SalesforceDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["salesforce_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SalesforceDataSource"]
            )
        )
    if data.get("CreateSalesforceDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_salesforce_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSalesforceDataSource"]
            )
        )
    if data.get("UpdateSalesforceDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_salesforce_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateSalesforceDataSource"]
            )
        )
    if data.get("ShareSalesforceDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_salesforce_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSalesforceDataSource"]
            )
        )
    if data.get("RadiantDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["radiant_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["RadiantDataSource"]
            )
        )
    if data.get("CreateRadiantDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_radiant_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateRadiantDataSource"]
            )
        )
    if data.get("UpdateRadiantDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_radiant_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateRadiantDataSource"]
            )
        )
    if data.get("ShareRadiantDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_radiant_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareRadiantDataSource"]
            )
        )
    if data.get("PayPalDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["pay_pal_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["PayPalDataSource"]
            )
        )
    if data.get("CreatePayPalDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_pay_pal_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreatePayPalDataSource"]
            )
        )
    if data.get("UpdatePayPalDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_pay_pal_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdatePayPalDataSource"]
            )
        )
    if data.get("SharePayPalDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_pay_pal_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SharePayPalDataSource"]
            )
        )
    if data.get("SquareDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["square_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SquareDataSource"]
            )
        )
    if data.get("CreateSquareDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_square_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateSquareDataSource"]
            )
        )
    if data.get("UpdateSquareDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_square_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateSquareDataSource"]
            )
        )
    if data.get("ShareSquareDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_square_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSquareDataSource"]
            )
        )
    if data.get("GitHubDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["git_hub_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GitHubDataSource"]
            )
        )
    if data.get("CreateGitHubDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_git_hub_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateGitHubDataSource"]
            )
        )
    if data.get("UpdateGitHubDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_git_hub_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateGitHubDataSource"]
            )
        )
    if data.get("ShareGitHubDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_git_hub_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGitHubDataSource"]
            )
        )
    if data.get("TwitterDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["twitter_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TwitterDataSource"]
            )
        )
    if data.get("CreateTwitterDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_twitter_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateTwitterDataSource"]
            )
        )
    if data.get("UpdateTwitterDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_twitter_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateTwitterDataSource"]
            )
        )
    if data.get("ShareTwitterDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_twitter_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareTwitterDataSource"]
            )
        )
    if data.get("JiraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["jira_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["JiraDataSource"]
            )
        )
    if data.get("CreateJiraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_jira_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateJiraDataSource"]
            )
        )
    if data.get("UpdateJiraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_jira_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateJiraDataSource"]
            )
        )
    if data.get("ShareJiraDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_jira_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareJiraDataSource"]
            )
        )
    if data.get("ServiceNowDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["service_now_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ServiceNowDataSource"]
            )
        )
    if data.get("CreateServiceNowDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_service_now_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateServiceNowDataSource"]
            )
        )
    if data.get("UpdateServiceNowDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_service_now_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateServiceNowDataSource"]
            )
        )
    if data.get("ShareServiceNowDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_service_now_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareServiceNowDataSource"]
            )
        )
    if data.get("AdobeAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["adobe_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["AdobeAnalyticsDataSource"]
            )
        )
    if data.get("CreateAdobeAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_adobe_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAdobeAnalyticsDataSource"]
            )
        )
    if data.get("UpdateAdobeAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_adobe_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateAdobeAnalyticsDataSource"]
            )
        )
    if data.get("ShareAdobeAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_adobe_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareAdobeAnalyticsDataSource"]
            )
        )
    if data.get("GoogleAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["google_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleAnalyticsDataSource"]
            )
        )
    if data.get("CreateGoogleAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_google_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateGoogleAnalyticsDataSource"]
            )
        )
    if data.get("UpdateGoogleAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_google_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateGoogleAnalyticsDataSource"]
            )
        )
    if data.get("ShareGoogleAnalyticsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_analytics_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleAnalyticsDataSource"]
            )
        )
    if data.get("GoogleSheetsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["google_sheets_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["GoogleSheetsDataSource"]
            )
        )
    if data.get("CreateGoogleSheetsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_google_sheets_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateGoogleSheetsDataSource"]
            )
        )
    if data.get("UpdateGoogleSheetsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_google_sheets_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateGoogleSheetsDataSource"]
            )
        )
    if data.get("ShareGoogleSheetsDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_google_sheets_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareGoogleSheetsDataSource"]
            )
        )
    if data.get("DocumentDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["document_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DocumentDbDataSource"]
            )
        )
    if data.get("CreateDocumentDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_document_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDocumentDbDataSource"]
            )
        )
    if data.get("UpdateDocumentDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_document_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateDocumentDbDataSource"]
            )
        )
    if data.get("ShareDocumentDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_document_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDocumentDbDataSource"]
            )
        )
    if data.get("MongoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["mongo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MongoDbDataSource"]
            )
        )
    if data.get("CreateMongoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_mongo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateMongoDbDataSource"]
            )
        )
    if data.get("UpdateMongoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_mongo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateMongoDbDataSource"]
            )
        )
    if data.get("ShareMongoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_mongo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMongoDbDataSource"]
            )
        )
    if data.get("MongoAtlasDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["mongo_atlas_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["MongoAtlasDataSource"]
            )
        )
    if data.get("CreateMongoAtlasDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_mongo_atlas_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateMongoAtlasDataSource"]
            )
        )
    if data.get("UpdateMongoAtlasDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_mongo_atlas_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateMongoAtlasDataSource"]
            )
        )
    if data.get("ShareMongoAtlasDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_mongo_atlas_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareMongoAtlasDataSource"]
            )
        )
    if data.get("DynamoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["dynamo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["DynamoDbDataSource"]
            )
        )
    if data.get("CreateDynamoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["create_dynamo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateDynamoDbDataSource"]
            )
        )
    if data.get("UpdateDynamoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["update_dynamo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UpdateDynamoDbDataSource"]
            )
        )
    if data.get("ShareDynamoDbDataSource") is not None:
        import capo_quicksight.types.capability_state

        out["share_dynamo_db_data_source"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareDynamoDbDataSource"]
            )
        )
    if data.get("RemoteManagedBrowserAutomation") is not None:
        import capo_quicksight.types.capability_state

        out["remote_managed_browser_automation"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["RemoteManagedBrowserAutomation"]
            )
        )
    if data.get("BrowserAutomation") is not None:
        import capo_quicksight.types.capability_state

        out["browser_automation"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["BrowserAutomation"]
            )
        )
    if data.get("EngramBuilder") is not None:
        import capo_quicksight.types.capability_state

        out["engram_builder"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["EngramBuilder"]
            )
        )
    if data.get("KnowledgeMemory") is not None:
        import capo_quicksight.types.capability_state

        out["knowledge_memory"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["KnowledgeMemory"]
            )
        )
    if data.get("CreateAndUpdateBrandKit") is not None:
        import capo_quicksight.types.capability_state

        out["create_and_update_brand_kit"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CreateAndUpdateBrandKit"]
            )
        )
    if data.get("CodeExecution") is not None:
        import capo_quicksight.types.capability_state

        out["code_execution"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["CodeExecution"]
            )
        )
    if data.get("ShareFlows") is not None:
        import capo_quicksight.types.capability_state

        out["share_flows"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ShareFlows"]
        )
    if data.get("ShareFlowsWithNamespace") is not None:
        import capo_quicksight.types.capability_state

        out["share_flows_with_namespace"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareFlowsWithNamespace"]
            )
        )
    if data.get("ImageGeneration") is not None:
        import capo_quicksight.types.capability_state

        out["image_generation"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ImageGeneration"]
            )
        )
    if data.get("TaskManagement") is not None:
        import capo_quicksight.types.capability_state

        out["task_management"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["TaskManagement"]
            )
        )
    if data.get("QuickDesktop") is not None:
        import capo_quicksight.types.capability_state

        out["quick_desktop"] = capo_quicksight.types.capability_state._deserialize_json(
            data["QuickDesktop"]
        )
    if data.get("ChatNotifications") is not None:
        import capo_quicksight.types.capability_state

        out["chat_notifications"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ChatNotifications"]
            )
        )
    if data.get("Skill") is not None:
        import capo_quicksight.types.capability_state

        out["skill"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Skill"]
        )
    if data.get("ShareSkill") is not None:
        import capo_quicksight.types.capability_state

        out["share_skill"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ShareSkill"]
        )
    if data.get("ShareSkillWithNamespace") is not None:
        import capo_quicksight.types.capability_state

        out["share_skill_with_namespace"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ShareSkillWithNamespace"]
            )
        )
    if data.get("Plugin") is not None:
        import capo_quicksight.types.capability_state

        out["plugin"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Plugin"]
        )
    if data.get("SharePlugin") is not None:
        import capo_quicksight.types.capability_state

        out["share_plugin"] = capo_quicksight.types.capability_state._deserialize_json(
            data["SharePlugin"]
        )
    if data.get("UseSmartApprovals") is not None:
        import capo_quicksight.types.capability_state

        out["use_smart_approvals"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseSmartApprovals"]
            )
        )
    if data.get("UseVoiceMode") is not None:
        import capo_quicksight.types.capability_state

        out["use_voice_mode"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["UseVoiceMode"]
            )
        )
    if data.get("ManageTriggers") is not None:
        import capo_quicksight.types.capability_state

        out["manage_triggers"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["ManageTriggers"]
            )
        )
    if data.get("Briefing") is not None:
        import capo_quicksight.types.capability_state

        out["briefing"] = capo_quicksight.types.capability_state._deserialize_json(
            data["Briefing"]
        )
    if data.get("ACPAgents") is not None:
        import capo_quicksight.types.capability_state

        out["acp_agents"] = capo_quicksight.types.capability_state._deserialize_json(
            data["ACPAgents"]
        )
    if data.get("SetSkillDefaultInstall") is not None:
        import capo_quicksight.types.capability_state

        out["set_skill_default_install"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SetSkillDefaultInstall"]
            )
        )
    if data.get("SetSkillDefaultInstallForNamespace") is not None:
        import capo_quicksight.types.capability_state

        out["set_skill_default_install_for_namespace"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SetSkillDefaultInstallForNamespace"]
            )
        )
    if data.get("SetChatAgentDefaultInstall") is not None:
        import capo_quicksight.types.capability_state

        out["set_chat_agent_default_install"] = (
            capo_quicksight.types.capability_state._deserialize_json(
                data["SetChatAgentDefaultInstall"]
            )
        )
    return out
