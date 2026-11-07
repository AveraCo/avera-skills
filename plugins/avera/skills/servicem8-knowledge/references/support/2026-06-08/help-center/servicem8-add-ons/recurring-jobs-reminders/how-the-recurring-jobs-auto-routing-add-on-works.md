> ## Documentation Index
> Fetch the complete documentation index at: https://support.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# How the Recurring Jobs Auto-Routing Add-on works

> Learn about how the Recurring Jobs Auto-Routing Add-on works in ServiceM8.

If recurring work is a major part of your business, route optimisation can make a huge difference to your efficiency. With the Recurring Jobs Auto-Routing Add-on, you can set ServiceM8 to routinely process and schedule all recurring jobs, automatically. ServiceM8 will review and schedule the job times and staff to optimise efficiency and minimise distance travelled.

The Recurring Jobs Auto-Routing add-on works in conjunction with the [Services Add-on](/help-center/servicem8-add-ons/services-online-booking/introduction-to-the-services-add-on). Services can be applied to recurring jobs in the Recurring Job card.

The Recurring Jobs Auto-Routing Add-on can then routinely process and schedule all recurring “Services” jobs, according to the Recurring Job Confirmation timeframe set in **Settings > Preferences > Recurring Jobs** e.g. if the Recurring Jobs Confirmation timeframe is set at 1 week, on a Monday the Auto-Routing Add-on will review and schedule all recurring “Services” jobs for the following Monday, and schedule the job times and staff to optimise efficiency and minimise distance travelled.

**Note:** The Recurring Jobs Auto-Routing Add-on will only work with recurring jobs for which a 'Service' has been applied (see the [Services Add-on](/help-center/servicem8-add-ons/services-online-booking/introduction-to-the-services-add-on) for more info on Services). Applying a 'Service' is necessary as this is how ServiceM8 knows the job's duration, and which staff in the business are capable of doing the job, in order to automatically process and schedule the jobs.

## First, you will need to activate the Recurring Jobs Auto-Routing Add-on in the ServiceM8 Add-ons page

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/767/original/689e8648-2500-45ee-a3df-d02b3a1379e0.png?1509142247)

## Ensure that you have configured your Services accordingly

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/765/medium/28d2d019-3f5d-402a-83ec-58957019edb3.png?1509142245)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/765/original/28d2d019-3f5d-402a-83ec-58957019edb3.png?1509142245)

## Set how far out you'd like jobs to be automatically scheduled

[![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/769/medium/8320b731-8e2f-4f3b-b32d-f05fe3e46ffd.png?1509142250)](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/769/original/8320b731-8e2f-4f3b-b32d-f05fe3e46ffd.png?1509142250)

## Click New Recurring Job from the Dispatch Board

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/759/original/b8dbac30-e3f1-475e-a1ad-61a2317417d0.png?1509142236)

## Select the Service you want to use for the recurring job

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/763/original/7fefc80e-3889-4f59-b894-deadbcccaeaf.png?1509142242)

## And make sure you set "Automatic" for the Time and Staff Member fields

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/761/original/ee47fc57-7239-466c-a8a6-4ac756bc0b59.png?1509142239)

## Then ServiceM8 will automatically schedule recurring 'Service' jobs (according to the Recurring Jobs Confirmation timeframe), in the most efficient order, taking into account travel time and staff schedules

![](https://s3.amazonaws.com/screensteps_live/image_assets/assets/001/089/771/original/4540f74a-dc2d-4dfb-a875-bef7bb856fc7.png?1509142253)

**Note:** Rules and limitations of Recurring jobs Auto-routing:

* The recurring jobs system will never move a job to a date outside its recurrence date (e.g. if it recurrence pattern says the job recurs on 8th of a month, the system will never schedule it for any other day even if “Time” and “Staff” are both set to Automatic)
* When “Time” is set to a specific time (e.g. 9:00AM), the recurring jobs system is locked into that start time and can not assign anything else, even if it would cause double bookings
* When “Staff Member” is set to a specific staff member, the recurring jobs system is locked into that staff member and can not assign anything else, even if it would cause double bookings
* The recurring jobs system has **one** opportunity to choose the scheduled time/staff of the bookings, and that is when the “unactivated” booking (show in yellow on the schedule) is turned into a real job and is assigned a job number. This happens by default 7 days prior to the booking date, but this can be changed in preferences

When the recurring jobs system activates all the jobs for a particular day it will rearrange all of those jobs into the best time/staff slots it can at that moment, but once that process has completed they will not be moved again. Changing the settings for a recurring job will never have any effect on the jobs that have already been created (the ones shown in the “current” section of the preview window), and adding new recurring jobs will never rearrange existing bookings.
