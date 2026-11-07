> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How to connect ServiceM8 to n8n

> Learn how to connect ServiceM8 to n8n in ServiceM8.

n8n is a powerful, easy-to-use tool for connecting different apps and building workflows to automate repetitive tasks, streamline your processes, and save time. [Learn more about n8n.](https://n8n.io/integrations/servicem8/)

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-985-medium-N8N%20Support%20_%20Creating%20Customized%20Workflows_Hero.png" alt="" />](/images/009-665-985-N8N%20Support%20_%20Creating%20Customized%20Workflows_Hero.png)

In n8n, each trigger, action, or step in your workflow is called a “node.” ServiceM8 is available as a node, with a range of triggers and actions you can use. This means you can plug ServiceM8 into a workflow and set it up to:

* **Trigger** a workflow when something happens in ServiceM8 (for example, when a job's Status changes), or
* **Perform an action** in ServiceM8 as part of a workflow (for example, add a job note).

With these triggers and actions you can automate workflows inside ServiceM8, or between ServiceM8 and other apps — saving time and working smarter.

Below are the ServiceM8 triggers and actions you can use in n8n:

## Triggers

* Badge added to job
* Badge removed from job
* Customer accepted the quote
* Customer details updated
* Customer review submitted
* Form response submitted
* Full payment received for invoice
* Invoice sent to customer
* Job added to queue
* Job details modified
* Job marked as completed
* Job status changed
* New customer added
* New job created in the system
* New message received in inbox
* Note added to job
* Photo attached to job
* Proposal sent to customer
* Proposal viewed by customer
* Quote sent to customer
* Staff member arrived at job site
* Staff member ended shift
* Staff member left job site
* Staff member started shift
* Video attached to job

## Actions

**Client Actions**

* Get customer details
* Get multiple clients

**Job Actions**

* Add job note
* Create new job
* Create job from template
* Delete job
* Get job details
* Get multiple jobs
* Queue job
* Update job details

**Search Actions**

* Search everything
* Search specific type

**Email & SMS Actions**

* Send email
* Send text message

## How to connect ServiceM8 to n8n

To get started with n8n, you will need an n8n account. ServiceM8 works with both n8n Cloud (i.e. where your automations are hosted by n8n) and n8n Self-hosted.

1\. In n8n, start a new workflow, and search 'ServiceM8' in the nodes pane.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-971-medium-Screenshot%25202025-10-01%2520at%25209.04.23%25E2%2580%25A.png" alt="" />](/images/009-665-971-Screenshot%25202025-10-01%2520at%25209.04.23%25E2%2580%25A.png)

2\. Select 'ServiceM8' then click 'Install node'.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-973-medium-Screenshot%25202025-10-01%2520at%252010.25.17%25E2%2580%25.png" alt="" />](/images/009-665-973-Screenshot%25202025-10-01%2520at%252010.25.17%25E2%2580%25.png)

3\. Click a ServiceM8 trigger as your first step e.g. "On badge added to job"

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-975-medium-Screenshot%25202025-10-01%2520at%252010.28.07%25E2%2580%25.png" alt="" />](/images/009-665-975-Screenshot%25202025-10-01%2520at%252010.28.07%25E2%2580%25.png)

4\. In the 'Credential to connect with' field, select 'Create new credential'.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-978-medium-Screenshot%25202025-10-01%2520at%252010.30.27%25E2%2580%25.png" alt="" />](/images/009-665-978-Screenshot%25202025-10-01%2520at%252010.30.27%25E2%2580%25.png)

5\. In ServiceM8, go to Account > Settings > API Keys > Add API Key, and create a new API Key for n8n:

* **API Key Name:** Note that the 'API Key Name' will be the name attributed to actions in ServiceM8 e.g. if your API Key Name is "n8n" and your n8n workflow adds a Note to a job card, it will say 'by n8n' next to the Note in the job's Diary.
* **API Key Type — Read Only:** use this if your workflow only reads data from ServiceM8 (no changes or updates).
* **API Key Type — Full Access: r**equired if your workflow creates or updates records in ServiceM8 (e.g. add a Note, create a job).

Note that you can set up more than one set of ServiceM8 credentials and API Keys in n8n e.g. if you want to distinguish between workflows and automated n8n actions in ServiceM8, or provide different levels of access for different workflows.

When the key is generated, copy it and store it somewhere safe and secure. For security reasons:

* Keep your API Key private — never share it with anyone.
* Treat it like a password: if it’s ever exposed, delete it and create a new one.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-981-medium-Screenshot%25202025-10-01%2520at%252010.31.49%25E2%2580%25.png" alt="" />](/images/009-665-981-Screenshot%25202025-10-01%2520at%252010.31.49%25E2%2580%25.png)

6\. In n8n (after clicking 'Create new credential', as seen in Step 4), enter your API Key, then Save, to authenticate and connect your ServiceM8 and n8n accounts.

[<img src="https://mintlify.s3.us-west-1.amazonaws.com/servicem8/images/009-665-983-medium-Screenshot%25202025-10-01%2520at%252010.40.45%25E2%2580%25.png" alt="" />](/images/009-665-983-Screenshot%25202025-10-01%2520at%252010.40.45%25E2%2580%25.png)

7\. Done! You can now use ServiceM8 trigger and action nodes in n8n workflows.

## Getting Started & Support

For guidance on getting started with n8n, see the [n8n Learning Path](https://docs.n8n.io/learning-path/), the [n8n Community Forum](https://community.n8n.io/) and/or the [n8n YouTube channel.](https://www.youtube.com/watch?v=4BVTkqbn_tY\&list=PLlET0GsrLUL59YbxstZE71WszP3pVnZfI\&index=1)

If you believe an aspect of a ServiceM8 node isn’t working as it should, please contact ServiceM8 Support. However, please note that we can’t provide support for:

* Designing or building your n8n workflows
* Troubleshooting custom workflow logic or errors
* Advising on how to connect or configure other apps in n8n

If you need help in these areas, please refer to the n8n resources above and/or consider engaging a [ServiceM8 Partner](https://www.servicem8.com/partner-directory) who specialises in n8n.

**TIP:** If you share workflow JSON or specifics when asking for help (e.g. in emails, forums or with AI tools), always remove or replace any API keys and sensitive/personal data first.

If you believe an aspect of n8n isn't working as it should, please contact [n8n Support.](https://n8n.io/support/)
