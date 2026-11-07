> ## Documentation Index
> Fetch the complete documentation index at: https://developer.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Send an SMS Message

**Important: Sending messages via this endpoint will incur SMS charges.**

Marketing and promotional SMS is not permitted. The **From** address of SMS messages sent via the Messaging API depends on the user's Country/Region. It may be alphanumeric or numeric, depending on the capabilities of the telecommunications system in that country. If the user has set up [Premium SMS](https://support.servicem8.com/hc/en-us/articles/200273364-Can-I-change-SMS-messages-to-come-from-my-business-name-rather-than-ServiceM8-) on their account, then their custom Sender ID will be used for any messages sent through the Messaging API.


# OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "version": "1.0.0",
    "title": "Messaging API",
    "description": "The ServiceM8 platform provides add-ons with messaging services. The advantage of sending messages via the platform is consistency. Your emails will take on email signatures users have pre-setup within their account, and Premium SMS services that users have enabled will be immediately available to your app.\n\n# Public Applications Only\nThe ServiceM8 Messaging API is only available to [Public Applications](/docs/authentication). You will need to implement OAuth 2.0 Authentication and obtain an access token before you can use the Messaging API.\n\n# Message Sending Quota\nYour ServiceM8 Email and SMS Services have a set of sending limits to regulate the number of email & sms messages that you can send and the rate at which you can send them. Sending limits benefit all ServiceM8 customers because they help to maintain the trusted relationship between ServiceM8, customers and addons.\n\nSending limits help you to gradually ramp up your sending activity and decrease the likelihood that a mis-configuration will send messages to customers incorrectly.\n\nThe ServiceM8 sending limits are:\n* **Sending Quota** – The maximum number of email/SMS messages that you can send in a 24-hour period. The sending quota reflects a rolling time period. Every time you try to send an email/SMS, ServiceM8 checks how many emails you sent in the previous 24 hours. As long as the total number of emails that you have sent is less than your quota, your send request will be accepted and your message will be sent. If you have already sent your full quota, your send request will be rejected with a throttling exception. For example, if your email sending quota is 500, and you sent 100 emails in the previous 24 hours, then you can send another 400 emails right away. If you have already sent 500 emails in the previous 24 hours, you will not be able to send more emails until some of the previous sending rolls out of its 24-hour window.\n* **Maximum Send Rate** – The maximum number of email/SMS messages that you can send per minute. You can exceed this limit for short bursts, but not for a sustained period of time.\n\n# What Happens When You Reach Your Sending Limits\nIf you reach your sending limits you will receive one of the following errors:\n* 429 Too Many Requests: Maximum sending rate exceeded\n* 429 Too Many Requests: Daily message quota exceeded\n\n# Increasing Your Quota\nYour sending limits will increase if you are sending high-quality messages and we detect that your utilisation is approaching your current limits. Often, the system will automatically increase your quota before you actually need it, and no further action is needed.\n\nIf your existing quota is not adequate for your needs and the system has not automatically increased your quota, you can open an Sending Quota Increase ticket in Support Center to increase your sending quota.\n"
  },
  "servers": [
    {
      "url": "https://api.servicem8.com"
    }
  ],
  "tags": [
    {
      "name": "SMS",
      "description": "Operations related to sending SMS messages"
    }
  ],
  "paths": {
    "/platform_service_sms": {
      "post": {
        "tags": [
          "SMS"
        ],
        "operationId": "send_sms",
        "summary": "Send an SMS Message",
        "description": "**Important: Sending messages via this endpoint will incur SMS charges.**\n\nMarketing and promotional SMS is not permitted. The **From** address of SMS messages sent via the Messaging API depends on the user's Country/Region. It may be alphanumeric or numeric, depending on the capabilities of the telecommunications system in that country. If the user has set up [Premium SMS](https://support.servicem8.com/hc/en-us/articles/200273364-Can-I-change-SMS-messages-to-come-from-my-business-name-rather-than-ServiceM8-) on their account, then their custom Sender ID will be used for any messages sent through the Messaging API.\n",
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/SMSMessage"
              }
            }
          }
        },
        "responses": {
          "200": {
            "description": "Success",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SendResult"
                },
                "examples": {
                  "success": {
                    "value": {
                      "errorCode": 0,
                      "message": "OK",
                      "messageID": "ABC1234",
                      "submittedAt": "2017-02-12T15:19:21+00:00",
                      "to": "+61412345678"
                    }
                  }
                }
              }
            }
          },
          "400": {
            "description": "Error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SendResult"
                },
                "examples": {
                  "error": {
                    "value": {
                      "errorCode": 400,
                      "message": "Invalid phone number",
                      "submittedAt": "2017-02-12T15:19:21+00:00"
                    }
                  }
                }
              }
            }
          },
          "429": {
            "description": "Too Many Requests",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/SendResult"
                },
                "examples": {
                  "rate-limit": {
                    "summary": "Maximum sending rate exceeded",
                    "value": {
                      "errorCode": 429,
                      "message": "Maximum sending rate exceeded"
                    }
                  },
                  "quota-exceeded": {
                    "summary": "Daily message quota exceeded",
                    "value": {
                      "errorCode": 429,
                      "message": "Daily message quota exceeded"
                    }
                  }
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "schemas": {
      "SMSMessage": {
        "type": "object",
        "required": [
          "to",
          "message"
        ],
        "properties": {
          "to": {
            "type": "string",
            "pattern": "^\\+[1-9]\\d{1,14}$",
            "description": "Phone number of the message recipient in E.164 format, including + prefix, country code and area code"
          },
          "message": {
            "type": "string",
            "maxLength": 1600,
            "description": "Content of the SMS message. Special characters are not supported. Messages longer than 153 characters will consume multiple SMS credits."
          },
          "regardingJobUUID": {
            "type": "string",
            "format": "uuid",
            "description": "UUID of the job that this message is regarding. This is used to link the message to the job in ServiceM8, causing the SMS to appear in the job diary. If you do not specify a job UUID, the message will not be linked to any job."
          }
        }
      },
      "SendResult": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "integer",
            "description": "Integer error code (0 for success)"
          },
          "message": {
            "type": "string",
            "description": "Human-readable description of the result of the Sending operation"
          },
          "messageID": {
            "type": "string",
            "description": "Unique reference number identifying the message that was sent"
          },
          "submittedAt": {
            "type": "string",
            "format": "date-time",
            "description": "ISO 8601 formatted date at which the message was submitted"
          },
          "to": {
            "type": "string",
            "description": "Recipient of the message that was sent (phone number or email address)"
          }
        }
      }
    }
  }
}
```