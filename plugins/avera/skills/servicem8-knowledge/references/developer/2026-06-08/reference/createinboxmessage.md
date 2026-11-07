> ## Documentation Index
> Fetch the complete documentation index at: https://developer.servicem8.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Create a new inbox message

Creates a new inbox message that will appear in the inbox

# OpenAPI definition

```json
{
  "openapi": "3.1.0",
  "info": {
    "title": "ServiceM8 API",
    "description": "Move your app forward with the ServiceM8 API\n\n\n\n## Limits and Throttling\nTo ensure continuous quality of service, API usage can be subject to throttling. The throttle will be applied once an API consumer reaches a certain \nthreshold in terms of a maximum number of requests per minute. Most clients will never hit this threshold, but those that do, will get met by a \nHTTP 429 Too Many Requests response code. \n \nThere is a limit of 180 requests per minute, if you reach this you will receive a HTTP 429 with a text body of \"Number of allowed API requests per minute exceeded\".\nThere is a limit of 20000 requests per day, if you reach this you will receive a HTTP 429 with a text body of \"Number of allowed API requests per day exceeded\".\n\nWe encourage all API developers to anticipate this error, and take appropriate measures like e.g. using a cached value from a previous call, or passing on a message to the end user that gets subjected to this behaviour (if any).\n\nLimits are per Addon per account.\n",
    "termsOfService": "https://www.servicem8.com/terms-of-service",
    "version": "1.0.0"
  },
  "servers": [
    {
      "url": "https://api.servicem8.com/api_1.0"
    }
  ],
  "security": [
    {
      "apiKey": []
    },
    {
      "oauth2": []
    }
  ],
  "paths": {
    "/inboxmessage.json": {
      "post": {
        "tags": [
          "Inbox"
        ],
        "operationId": "createInboxMessage",
        "summary": "Create a new inbox message",
        "description": "Creates a new inbox message that will appear in the inbox",
        "security": [
          {
            "apiKey": []
          },
          {
            "oauth2": [
              "publish_inbox"
            ]
          }
        ],
        "requestBody": {
          "required": true,
          "content": {
            "application/json": {
              "schema": {
                "$ref": "#/components/schemas/CreateInboxMessageRequest"
              }
            }
          }
        },
        "responses": {
          "201": {
            "description": "Message created successfully",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/InboxMessageDetail"
                }
              }
            }
          },
          "400": {
            "description": "Bad request - Invalid input",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "403": {
            "description": "Forbidden - Missing permission or OAuth scope",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "404": {
            "description": "Not found - Related entity not found",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          },
          "500": {
            "description": "Internal server error",
            "content": {
              "application/json": {
                "schema": {
                  "$ref": "#/components/schemas/Error"
                }
              }
            }
          }
        }
      }
    }
  },
  "components": {
    "securitySchemes": {
      "apiKey": {
        "type": "apiKey",
        "name": "X-Api-Key",
        "in": "header"
      },
      "oauth2": {
        "type": "oauth2",
        "flows": {
          "authorizationCode": {
            "authorizationUrl": "https://api.servicem8.com/oauth/authorize",
            "tokenUrl": "https://api.servicem8.com/oauth/access_token",
            "scopes": {
              "staff_locations": "Access to real-time GPS information about staff",
              "staff_activity": "Access to clock on, lunch break and clock off information about staff",
              "publish_sms": "Access to send SMS messages to customers and/or staff on your behalf. Note sending SMS messages will incur account charges.",
              "publish_email": "Access to send Email messages to customers and/or staff on your behalf",
              "vendor": "Access to basic account information",
              "vendor_logo": "Access to account logo",
              "vendor_email": "Access to account holder email address",
              "read_locations": "Read-only access to Location Endpoint",
              "manage_locations": "Full access to Location Endpoint",
              "read_staff": "Read-only access to Staff Endpoint",
              "manage_staff": "Full access to Staff Endpoint",
              "read_customers": "Read-only access to Company Endpoint",
              "manage_customers": "Full access to Company Endpoint",
              "read_customer_contacts": "Read-only access to CompanyContact Endpoint",
              "manage_customer_contacts": "Full access to CompanyContact Endpoint",
              "read_jobs": "Read-only access to Job Endpoint",
              "manage_jobs": "Full access to Job Endpoint",
              "create_jobs": "Ability to create jobs on behalf of account. Note creating jobs may incur account charges.",
              "read_job_contacts": "Read-only access to JobContact Endpoint",
              "manage_job_contacts": "Full access to JobContact Endpoint",
              "read_job_materials": "Read-only access to JobMaterials Endpoint",
              "manage_job_materials": "Full access to JobMaterials Endpoint",
              "read_job_categories": "Read-only access to Categories Endpoint",
              "manage_job_categories": "Full access to Categories Endpoint",
              "read_job_queues": "Read-only access to Job Queues Endpoint",
              "manage_job_queues": "Full access to Job Queues Endpoint",
              "read_tasks": "Read-only access to Tasks Endpoint",
              "manage_tasks": "Full access to Tasks Endpoint",
              "read_schedule": "Read-only access to JobActivity Endpoint",
              "manage_schedule": "Full access to JobActivity Endpoint",
              "read_inventory": "Read-only access to Materials Endpoint",
              "manage_inventory": "Full access to Materials Endpoint",
              "read_job_notes": "Read-only access to job notes",
              "publish_job_notes": "Ability to add new job notes",
              "read_job_photos": "Read-only access to job photos",
              "publish_job_photos": "Ability to add new job photos",
              "read_attachments": "Read-only access to Attachments Endpoint",
              "manage_attachments": "Full access to Attachments Endpoint",
              "read_inbox": "Read-only access to inbox messages",
              "read_messages": "Read-only access to staff messages",
              "manage_notifications": "Ability to read notifications and mark as read",
              "manage_templates": "Full-access to email, sms and document templates",
              "manage_badges": "Full-access to create/modify job badges",
              "read_assets": "Read-only access to Assets Endpoint",
              "manage_assets": "Full access to Assets Endpoint",
              "read_knowledge_base": "Read-only access to Knowledge Base Endpoint",
              "manage_knowledge_base": "Full access to Knowledge Base Endpoint"
            }
          }
        }
      }
    },
    "schemas": {
      "Error": {
        "type": "object",
        "properties": {
          "errorCode": {
            "type": "number",
            "format": "int32",
            "example": "1000"
          },
          "message": {
            "type": "string",
            "example": "An error occurred completing your request"
          }
        }
      },
      "InboxMessage": {
        "type": "object",
        "properties": {
          "uuid": {
            "type": "string",
            "format": "uuid"
          },
          "active": {
            "type": "boolean"
          },
          "edit_date": {
            "type": "string",
            "format": "date-time"
          },
          "timestamp": {
            "type": "string",
            "format": "date-time"
          },
          "read_timestamp": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "last_reply_timestamp": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "snooze_until_timestamp": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "read_by_staff_uuid": {
            "type": "string",
            "format": "uuid",
            "nullable": true
          },
          "from_name": {
            "type": "string"
          },
          "from_email": {
            "type": "string"
          },
          "to_email": {
            "type": "string"
          },
          "subject": {
            "type": "string"
          },
          "message_text": {
            "type": "string"
          },
          "message_html": {
            "type": "string"
          },
          "is_archived": {
            "type": "boolean"
          },
          "archived_timestamp": {
            "type": "string",
            "format": "date-time",
            "nullable": true
          },
          "archived_by_staff_uuid": {
            "type": "string",
            "format": "uuid",
            "nullable": true
          },
          "regarding_company_uuid": {
            "type": "string",
            "format": "uuid",
            "nullable": true
          },
          "converted_to_job_uuid": {
            "type": "string",
            "format": "uuid",
            "nullable": true
          },
          "job_template_uuid": {
            "type": "string",
            "format": "uuid",
            "nullable": true
          },
          "message_type": {
            "type": "string",
            "enum": [
              "email",
              "sms",
              "online_booking",
              "phone_call",
              "reminder",
              "form",
              "network_request",
              "supplier_invoice",
              "asset",
              "partner_lead",
              "automation"
            ]
          }
        }
      },
      "InboxMessageDetail": {
        "allOf": [
          {
            "$ref": "#/components/schemas/InboxMessage"
          },
          {
            "type": "object",
            "properties": {}
          }
        ]
      },
      "CreateInboxMessageRequest": {
        "type": "object",
        "required": [
          "subject",
          "message_text"
        ],
        "properties": {
          "subject": {
            "type": "string",
            "description": "Subject of the message"
          },
          "message_text": {
            "type": "string",
            "description": "Plain text content of the message"
          },
          "from_name": {
            "type": "string",
            "description": "Name of the sender"
          },
          "from_email": {
            "type": "string",
            "format": "email",
            "description": "Email address of the sender"
          },
          "json_data": {
            "type": "object",
            "description": "Additional data to be used when converting the message to a job",
            "additionalProperties": true
          },
          "jobData": {
            "type": "object",
            "description": "Structured job data that will be merged into json_data when converting the message to a job",
            "properties": {
              "contact_first": {
                "type": "string",
                "description": "Job contact first name"
              },
              "contact_last": {
                "type": "string",
                "description": "Job contact last name"
              },
              "company_name": {
                "type": "string",
                "description": "Company/customer name"
              },
              "email": {
                "type": "string",
                "format": "email",
                "description": "Primary email address"
              },
              "mobile": {
                "type": "string",
                "description": "Mobile phone number"
              },
              "phone_1": {
                "type": "string",
                "description": "Primary phone number"
              },
              "phone_2": {
                "type": "string",
                "description": "Secondary phone number"
              },
              "billing_contact_first": {
                "type": "string",
                "description": "Billing contact first name"
              },
              "billing_contact_last": {
                "type": "string",
                "description": "Billing contact last name"
              },
              "billing_email": {
                "type": "string",
                "format": "email",
                "description": "Billing email address"
              },
              "billing_mobile": {
                "type": "string",
                "description": "Billing mobile number"
              },
              "billing_attention": {
                "type": "string",
                "description": "Billing attention line"
              },
              "job_description": {
                "type": "string",
                "description": "Description of the job/work to be done"
              },
              "job_address": {
                "type": "string",
                "description": "Service location address"
              },
              "billing_address": {
                "type": "string",
                "description": "Billing address"
              },
              "work_done_description": {
                "type": "string",
                "description": "Description of completed work"
              }
            },
            "additionalProperties": false
          },
          "regarding_company_uuid": {
            "type": "string",
            "format": "uuid",
            "description": "UUID of the company this message is regarding"
          }
        }
      }
    }
  },
  "x-speakeasy-retries": {
    "strategy": "backoff",
    "backoff": {
      "initialInterval": 500,
      "maxInterval": 60000,
      "maxElapsedTime": 3600000,
      "exponent": 1.5
    },
    "statusCodes": [
      "5XX",
      "429"
    ],
    "retryConnectionErrors": true
  }
}
```