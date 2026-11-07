> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Queues - overview

> Get an overview of queues in ServiceM8.

<iframe src="https://fast.wistia.net/embed/iframe/9oav81udmm?seo=false&videoFoam=true" width="100%" height="400" frameBorder="0" allowFullScreen />

Job queues are virtual folders that let you manage jobs on hold - without losing sight of them. Using queues keeps your standard jobs lists uncluttered, so you can focus on the right jobs at the right time.

This article reviews the [two types of job queues](#types-of-job-queues), how [job queue expiry dates](#job-queue-expiry-dates) work, and provides [links to other relevant articles](#for-more-information).

**NOTE:** You can see jobs in, and send jobs to, queues from both the Online Dashboard and the ServiceM8 mobile app.

## Types of Job Queues

There are two types of job queues:

* **Regular queues**, which hold jobs waiting on an external action before work can progress. For example, you may be waiting for a part to arrive, or for a client to respond to a quote.

  * Default queues in ServiceM8 are *Parts on Order*, *Pending Quotes*, and *Workshop* - but you can customize or create any queue you'd like.

<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-995-831-12017499-898a-4520-8298-2a5871fdeb61.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=dffe85be75ffafca8da2c8bdaa6e46da" alt="assigning a job to a regular queue" width="359" height="135" data-path="images/004-995-831-12017499-898a-4520-8298-2a5871fdeb61.png" />

* **Assignable queues**, which hold jobs waiting on an internal action before work can progress. For example, you may need to place an order for a specific part for a job, or for a staff member to send a quote to a client.

  * Assignable queues are assigned to a specific staff member for completion within a specific time.
  * Jobs assigned to a staff member in an assignable queue will appear in that staff member's *For My Review* jobs list, and they will also receive a notification.

<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-995-835-86279395-6b1b-4028-8345-a6a0376becae.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=7feac6112f846cb9800b9722b053d069" alt="assigning a job to an assignable queue" width="360" height="160" data-path="images/004-995-835-86279395-6b1b-4028-8345-a6a0376becae.png" />

In both the Online Dashboard and the ServiceM8 mobile app, regular queue folders and assignable queue folders are coloured differently. In the example below, there is one assignable queue (*Order parts*), and the others are all regular queues.

[<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-995-839-medium-55e44dbc-43ba-4d46-a74c-5356fe27012f.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=c2d09ed4a8ee75e97c1c0ac5bfa2210e" alt="example of different coloured folders for types of queues" width="855" height="390" data-path="images/004-995-839-medium-55e44dbc-43ba-4d46-a74c-5356fe27012f.png" />](/images/004-995-839-55e44dbc-43ba-4d46-a74c-5356fe27012f.png)

<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-995-841-2e01dbc2-67f6-49de-b4d5-0e10a162b7ca.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=7353b996f05929aed586bf038e524cdc" alt="queue folders shown in app" width="342" height="699" data-path="images/004-995-841-2e01dbc2-67f6-49de-b4d5-0e10a162b7ca.png" />

## Job queue expiry dates

All jobs in queues have expiry dates.

If a job is still in a queue on the expiry date, it is flagged for review in the *Queues* view on the Dispatch Board. It also automatically appears in the *Action Required and Unscheduled* jobs lists for further action, which can be seen on both the Online Dashboard and the ServiceM8 mobile app.

In the example below, Job #108 is in the *Pending Quotes* queue past the expiry date. It is flagged in the *Queues* view on the Dispatch Board, and can be seen in the *Action Required* jobs list.

[<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-997-961-medium-f6551dea-afc6-45fd-b014-3bc476a14f4c.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=070ad2a7fdd7eb775a7af9f6c635ec1a" alt="job expired from queue" width="855" height="304" data-path="images/004-997-961-medium-f6551dea-afc6-45fd-b014-3bc476a14f4c.png" />](/images/004-997-961-f6551dea-afc6-45fd-b014-3bc476a14f4c.png)

The same expired job is also flagged and highlighted with a lighter background in the queue on the ServiceM8 mobile app.

<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-997-965-519b1ce9-a454-413d-8363-ecd8ce2a26ac.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=442a1ca853a9599e273ae93eef86ecb2" alt="job expired from queue - mobile app view" width="342" height="702" data-path="images/004-997-965-519b1ce9-a454-413d-8363-ecd8ce2a26ac.png" />

You can set default expiration windows for each individual queue, but expiry dates can always be customized by jobs.

For example, if you have a job in the *Parts on Order* queue and you know the part usually arrives within 2 days, you can set your expiry date to 3 days out.

* If the part arrives earlier, the job can be removed from the queue and scheduled as usual.
* If the part has not arrived by the third day, then the job is flagged in the queue and appears in the *Action Required* list, prompting you to take action (such as following up with the supplier).

Assignable queues typically have a much shorter expiry window, since they require a staff member to take action before work can progress. An expired job in an assignable queue can be reassigned to the same staff member, or to another staff member.

[<img src="https://mintcdn.com/servicem8/TU_Olz8U-YTVojnA/images/004-995-845-medium-055c77e9-ac63-4df2-b544-03ebbee95541.png?fit=max&auto=format&n=TU_Olz8U-YTVojnA&q=85&s=965e9a38e0c26c732221b12b4ee2435a" alt="job queue settings - default timeframes" width="855" height="470" data-path="images/004-995-845-medium-055c77e9-ac63-4df2-b544-03ebbee95541.png" />](/images/004-995-845-055c77e9-ac63-4df2-b544-03ebbee95541.png)

## For more information

To learn how to use queues in your daily workflow, see [Manage jobs with queues](/help-center/desktop/more-on-the-online-dashboard/how-to-manage-jobs-with-queues).

To learn how to set up regular queues and assignable queues, see [Set up queues](/help-center/advanced-setup/advanced-setup/how-to-set-up-queues).
