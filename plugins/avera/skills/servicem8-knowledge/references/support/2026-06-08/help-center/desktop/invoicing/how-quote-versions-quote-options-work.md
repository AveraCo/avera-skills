> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How Quote Versions & Quote Options Work

> Learn about how Quote Versions & Quote Options Work in ServiceM8.

Sometimes you need to draft several versions of a quote before deciding which to issue to a client. It’s also common for clients to request several quotes for varying scopes of work, for them to consider. Here’s how you can easily manage the generation and issue of quotes to clients in these scenarios.

You can manage Quote Versions and Quote Options in the online dashboard only.

## Quote Versions

Every time you produce a quote template on a job, it creates a snapshot of the price, materials, and ‘Work Completed’ description for that specific quote. These are called ‘Versions’.

To review versions of a quote created, in the Job Diary, hover over the quote line item, and click the down arrow in the top right to reveal the Version History option:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/903/original/829ad71c-f427-494c-acce-f7f5c62f4207.png?1537002907)

Browse the various versions of the quote created, and click the down-arrow in the top right to **Rename** or **Restore** a version:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/899/original/d0c6d68f-b9d4-47e6-b8ef-f9a31380eede.png?1537002902)

**Renaming** a version will open a text box in which you can edit the name of the PDF quote. This will also cause the version to be displayed as a separate PDF in the job diary.

**Restoring** a version will restore that version’s price, billable items, and description of ‘Work Completed’ to the Quotes & Invoicing tab of the job card.

Other important notes on versions:

* Invoices produced against a job are also saved in versions.
* Only Quotes can be renamed or restored. Invoices cannot be renamed or restored.
* The deciding factor of whether a Quote or Invoice PDF will display as a separate item in the Job Diary is whether its name is different to the previous version. This is why, when you rename a version of a quote, it is separated out into its own line item in the Job Diary.

If your preferences for the naming of quotes and invoices is set to include the price of the job in the name of the PDF, then if the total price changes between versions you generate, this will cause each new version to display as a separate item in the Job Diary:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/894/original/899c25bc-0a37-4831-a316-c888ff746c61.png?1537002895)

However, if your quote and invoice naming preference is set to one of the options which does not include the job price (e.g. “**Johns Plumbing Invoice (Job Number)**"), then the name of the PDF will not change between versions, regardless of whether the prices are different, and the only way to display individual versions in the Job Diary will be to **Rename** them.

## Quote Options

You can produce and issue multiple quotes or estimates for clients to consider, based on different scenarios or scopes of work for the same job.

To do so, each “option” you want to issue to the client for consideration must display as a separate PDF line item in the Job Diary (see instructions under Quote versions above).

Then, email or SMS the quote options to the client. For issue by email, each option will be available to attach to the email from the Smart Attachments pane.

**IMPORTANT**: ensure your email and SMS templates includes the special merge field for clients to view the quote online (this is already included in default email & SMS templates for issuing quotes). This creates a unique link to an online quote-viewing webpage:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/895/original/9d3ecbb7-6d68-4132-8350-918b7d862f51.png?1537002897)

The merge field should be placed somewhere in the body of the message in your email or SMS templates, exactly as follows: **\{document} .** See this article for more information of [Email & SMS templates](/help-center/advanced-setup/email-sms-templates/creating-your-own-email-template).

Having an online quote portal makes it easier for clients to view the various quote options you’ve sent them:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/890/original/04bbdd07-edc1-477f-8096-773bd92678a8.png?1537002888)

You can even make further versions available for the client to view through the online portal, directly from the Job Diary, by clicking the down-arrow next to the desired option and selecting ‘Make visible to Client’.

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/892/original/99df6f0b-9544-427f-a2b9-533d0eabe166.png?1537002892)

Similarly, you can remove a version from the online portal if it’s no longer needed, by clicking 'Hide from Client':

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/919/451/original/9bb4af9b-304a-4d0e-8aa7-f7eca8e3e4d3.png?1537066086)

Through their online quote portal, the client can accept the option that they’d like to proceed with:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/897/original/d8e268bd-07e5-4410-8e3a-1e67b066a509.png?1537002899)

This will automatically update the job status from a Quote to a Work Order, restore the job’s billable items, price and description of ‘Work Completed’ to the version which was accepted, and add a note to the Job Diary stating which quote option the client accepted.

However, if the client calls or emails to accept one of the options, you can find the relevant version in the Job Diary, click its down-arrow, and select ‘Apply to job’.

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/917/901/original/e8ea468c-7030-4cf1-9a4b-42865a3e4f4a.png?1537002904)

***

## Related articles

<Columns cols={2}>
  <Card title="How to build and send your first quote" icon="arrow-right" href="/help-center/desktop/basics/how-to-build-and-send-your-first-quote" horizontal />

  <Card title="Collecting a customer's signature for quote or invoice sign off" icon="arrow-right" href="/help-center/app/basics/collecting-a-customers-signature-for-quote-or-invoice-sign-off" horizontal />

  <Card title="How to create an invoice online" icon="arrow-right" href="/help-center/desktop/basics/how-to-create-an-invoice-online" horizontal />
</Columns>

## Related FAQs

* [How do I send multiple quotes to a client?](/questions/jobs/multiple-jobs-client-send-them-individual-quotes-each-job-rather-than-gr)
