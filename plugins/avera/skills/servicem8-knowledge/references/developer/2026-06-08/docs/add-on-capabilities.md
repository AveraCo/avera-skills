> ## Documentation Index
> Fetch the complete documentation index at: https://developer.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Add-on Capabilities

Add-ons can provide functionality by using the various ServiceM8 APIs, by extending the ServiceM8 user interface, or both.

# Extend the ServiceM8 UI

There are currently three ways that add-ons can extend the ServiceM8 UI:

* Job Actions
* Client Actions
* Menu Items

## Job Actions

* Allows you to add one or more job actions within the job card
* Add-ons can provide actions for web, app or both

<Image title="Screen Shot 2017-03-28 at 6.19.09 PM.png" alt={951} src="https://files.readme.io/3915e5c-Screen_Shot_2017-03-28_at_6.19.09_PM.png">
  An example Job action ‘Hello Action’ from one of the sample addons
</Image>

<Image title="Screen Shot 2017-03-28 at 6.19.32 PM.png" alt={400} src="https://files.readme.io/1e77539-Screen_Shot_2017-03-28_at_6.19.32_PM.png">
  An example Job action ‘Hello Job Action’ inside the ServiceM8 app from one of the sample addons
</Image>

## Client Actions

* Allows you to add one or more client actions within the client card
* Add-ons can provide actions for web, app or both

<Image title="Screen Shot 2017-03-28 at 6.19.54 PM.png" alt={349} src="https://files.readme.io/e7521e6-Screen_Shot_2017-03-28_at_6.19.54_PM.png">
  An example Client action ‘Hello Client Action’ inside the ServiceM8 app from one of the sample addons
</Image>

## Add-on Menu Items

* Allows you to add new menu items to ServiceM8
* Under the ‘Add-ons’ menu on web platform
* Under the ‘More…’ menu on ServiceM8 app
* Gives you a complete canvas to render your add-on within the ServiceM8 UX

# Extend your add-on with the ServiceM8 API

In addition to add-ons being able to extend the ServiceM8 UI, add-ons can add further value using the ServiceM8 API. The API allows account data to be added/modified as required and can be broken down into the following endpoints and actions.

## REST API

Add-ons can take advantage of the ServiceM8 REST API to receive and change account data. Add-ons authenticate with the api using their OAuth credentials. For more information on interacting with the REST API go to :

[Rest API](https://developer.servicem8.com/docs/rest-overview)

## Send Email Messages

Add-ons can send emails on behalf of ServiceM8 accounts, can take advantage of pre-set customer signatures and not deal with the complexities of managing replies and messaging infrastructure. For more information on sending emails go to:

[Messaging Services API](https://developer.servicem8.com/docs/messaging-overview)

## Send Text Messages

Add-ons can send SMS/Text messages on behalf of ServiceM8 accounts. For more information on sending text messages go to :

[Messaging Services API](https://developer.servicem8.com/docs/messaging-overview)

## Post to the Activity Feed

Add-ons can post status messages/updates to the Activity feed, which is visible to staff on the web and via the mobile app. Several variations of activity posts are available:

* Text Post
* Image Post
* Video Post

Some post messages can also contain an action, so the user is able to tap on the post and navigate view further information or complete a required task

## PDF Document Generation

Add-ons can produce PDF documents populated with ServiceM8 account data, such as quote and invoice templates. For more information on producing pdf document templates go to:

[Document Templates API](https://developer.servicem8.com/docs/document-templates-overview)

## Custom Fields

Add-ons can add unique custom fields to each ServiceM8 account. For more information on creating and managing custom fields, go to :

[Custom Fields API](https://developer.servicem8.com/docs/custom-fields-overview)