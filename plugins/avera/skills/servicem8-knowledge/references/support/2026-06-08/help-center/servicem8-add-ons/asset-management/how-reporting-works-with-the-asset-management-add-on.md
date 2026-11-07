> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How Reporting works with the Asset Management add-on

> Learn about how Reporting works with the Asset Management add-on in ServiceM8.

**ServiceM8 includes two types of reports that you can generate for Assets:**

* **Asset Registers;** and
* **Service Reports.**

## Asset Register

The **Asset Register** is a PDF report which includes all assets for a single customer. You can manually produce an Asset Register when required in your Online Dashboard — go to Settings > Assets > Asset Register.

This report is useful for providing your customers with a single consolidated list of all the Assets which you service for them. You can choose whether to create a complete report containing all Asset Types, or only certain Asset Types, then generate the PDF document. Each Asset Type will start on a new page in the report:

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/221/medium/0b5d4582-d5b6-4ea2-815d-ca7304bd45e6.png?1537247228)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/221/original/0b5d4582-d5b6-4ea2-815d-ca7304bd45e6.png?1537247228)

Upon generation of the Asset Register, you will have the option to directly download the PDF within the document window.

A copy of the PDF will also automatically save to the relevant client's Client Diary, which can be viewed by navigating to Clients and opening the relevant client.

## Service Report

The Service Report is a PDF report showing all assets that had a Form completed on them within a single job. Service Reports are automatically generated on job completion (i.e. when the Job Status is updated to Completed) if any Forms were completed for Assets on that job.

These automatically generated Service Reports are saved to the Job Diary. You can email this report to the customer after job completion to provide a record of what has been done on the job:

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/082/medium/Screen_Shot_2018-09-18_at_1.47.09_pm.png?1537244263)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/082/original/Screen_Shot_2018-09-18_at_1.47.09_pm.png?1537244263)

## How the Report Templates Work

Asset Registers and Service Reports both use the same document template. The report consists of a heading section, a table with one Asset per row, and a footer section. You can customise the columns of this template to show the data that you require. The template is configurable for each Asset Type, so you can select only the columns that are relevant for that Asset Type (e.g. you might require the Odometer Reading on a report for “Vehicle” Assets, but this would not be relevant for “Appliance” Assets).

If you generate an Asset Register or Service Report which includes multiple Asset Types (e.g. if you serviced Fire Extinguishers and Smoke Alarms on a single job), the system will use your template settings to generate a report for each different Asset Type, then merge the results together into a single document.

## Setting up your Asset Reporting Template

You can configure template settings for each different Asset Type you’ve created. To do this, go to Settings > Assets and click the “Setup Asset Types” button. Next, click the “Template Setup” button for the Asset Type you want to set up.

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/114/medium/Screen_Shot_2018-09-18_at_1.53.25_pm.png?1537244704)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/114/original/Screen_Shot_2018-09-18_at_1.53.25_pm.png?1537244704)

This starts the Template Setup wizard. You can choose up to 10 fields to be shown on reports. By default, reports will show the Asset Name and the Asset Fields you have created, but you can also show results of any question from any Forms completed on the Asset. This is useful for showing the results of inspections or servicing that you have created Forms for.

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/116/medium/Screen_Shot_2018-09-18_at_1.56.11_pm.png?1537244813)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/116/original/Screen_Shot_2018-09-18_at_1.56.11_pm.png?1537244813)

Note that because any Form can be completed for any asset, the list of options can be very long, so you can type any part of any Form question to filter the list and quickly find the question you’re looking for.

Next you can configure the Title and Notes sections of the document. You can use this to include extra information for your clients, such as including references to relevant standards or legislation for the Assets that you service:

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/135/medium/Screen_Shot_2018-09-18_at_2.05.07_pm.png?1537245341)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/135/original/Screen_Shot_2018-09-18_at_2.05.07_pm.png?1537245341)

Finally, you can see a Preview of the Template Settings you’ve selected. If you’re happy with the appearance of the document, you can click the Next button to confirm your template settings. Otherwise, you can use the Back button to go back and make further changes:

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/136/medium/Screen_Shot_2018-09-18_at_2.11.11_pm.png?1537245699)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/136/original/Screen_Shot_2018-09-18_at_2.11.11_pm.png?1537245699)

Once you finish the Template Setup wizard, the template will be applied to the selected Asset Type. You can open the Asset Type window and click the “Download” button to download the MS Word document template and apply further customisations if required. Once you have finished your changes, click the “Replace” button to upload your modified template.

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/138/medium/Screen_Shot_2018-09-18_at_2.13.58_pm.png?1537245987)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/138/original/Screen_Shot_2018-09-18_at_2.13.58_pm.png?1537245987)

Notes about customising your Asset Report template:

* The selected columns are not part of the template itself. To change the columns you will need to complete the Template Setup wizard again.

* The Template Setup wizard will replace any custom template you have uploaded. If you need to change the columns for a customised template, you’ll need to download the template, then go through the wizard to setup the new columns, then re-upload your customised MS Word template.

## Producing an Asset Register

To produce an Asset Register which shows all Assets for a single client, go to Settings > Assets and click the Asset Register button at the top right.

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/199/medium/Screen_Shot_2018-09-18_at_1.53.04_pm.png?1537246504)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/199/original/Screen_Shot_2018-09-18_at_1.53.04_pm.png?1537246504)

This starts the Asset Register wizard. The first step is to select the customer or site which you would like to produce an Asset Register for:

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/058/medium/23bc6c19-6c01-43ab-aa9b-92e65981e180.png?1537243612)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/058/original/23bc6c19-6c01-43ab-aa9b-92e65981e180.png?1537243612)

Next, select the Asset Types which should be included on the Asset Register. If you select multiple Asset Types, the template settings for each Asset Type will be used to produce a report for those Assets, then the sections will be merged together to produce a single PDF Asset Register document.

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/203/medium/f7f0baa4-5326-4b09-859a-282306017562.png?1537246511)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/203/original/f7f0baa4-5326-4b09-859a-282306017562.png?1537246511)

Click Next to produce the Asset Register. The PDF document will be shown in the wizard, and will also be saved to the Client Diary.

## Producing a Service Report

Service Reports are automatically generated on job completion if any Forms were completed for Assets on that job. If Forms were completed for multiple Asset Types on the Job, the template settings for each Asset Type will be used to produce a report for those Assets, then the sections will be merged together to produce a single PDF Service Report document.

The Service Report can be found in the Job Diary, and in most cases should be available within a minute or two of completing the Job:

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/923/201/original/3b68244b-b819-4687-ba61-6bc6a7910647.png?1537246508)
