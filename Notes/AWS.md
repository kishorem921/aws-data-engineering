**AWS**



**IAM--**



&#x09;\* **IAM User** - An IAM user is a permanent identity with long-term credentials (like a password or access keys) meant for a specific person or system, 

&#x09;\* **IAM Role** - IAM role is an identity without permanent credentials that trusted users, applications, or AWS services assume for temporary access.

&#x09;\* **IAM Groups** - IAM group is used for organizing multiple IAM users into a single group regarding their jobs and access. So they can get same policies at once.

&#x09;\* **IAM Policy** - IAM policy is used for specifies what action is allowed or denied on which resources. Policies can be attached to groups, users, roles.







**IAM Policies--**



&#x09;\* An IAM Policy is a JSON file that defines who can do what on which resources. (Yaaru entha service la enna pannanum nu rules ku per than IAM policy)

&#x09;\* eg:- {

&#x20;   		"Effect": "Allow",        # Giving permission (allow or deny)

&#x20;   		"Action": "s3:GetObject", # what can do (s3:GetObject - read file, s3:PutObject - upload/write file, s3:DeleteObject - delete file)

&#x20;   		"Resource": "\*"		  # where and which specific resource

&#x09;       }



&#x09;\* real time example - Glue Job (if a glue job needs access for S3 data)

&#x20;   				 ↓

&#x09;		      IAM Role

&#x20;    				 ↓

&#x09;		      Policy

&#x20;    				 ↓

&#x09;		     Access S3





**S3--**



&#x09;\* S3 stands for simple storage service

&#x09;\* Object storage service to store files of any size

&#x09;\* Bucket - container for files as object storage. eg:- s3://employee-data

&#x09;\* object - Actual file stored in a bucket. eg:- .csv, .json, .parquet

&#x09;\* Data Engineering Use Cases



&#x09;	- Data Lakes

&#x09;	- CSV Storage

&#x09;	- JSON Storage

&#x09;	- Parquet Storage

&#x09;	- Log Storage

&#x09;	- Backup Storage 



\## Typical Data Pipeline



Source

&#x20; ↓

S3

&#x20; ↓

Spark / Glue

&#x20; ↓

Redshift

&#x20; ↓

Dashboard







**Types of S3 storage services** - 

&#x09;

**S3 Standard** - eg:- (for Daily ETL Files, Active customer data)

&#x09;	

&#x09;	\* for frequently accessed data. 



&#x09;	\* Fast retrieval

&#x09;	

&#x09;	\*Highest storage cost.



**S3 Standard Infrequent Access** - eg:-(For Monthly reports, Historical Dashboards, Past year sales data)



&#x09;	\* Lower storage cost

&#x09;

&#x09;	\* Quick retrieval



&#x09;	\* Occasional access



**S3 Glacier** - eg:- (For Backups, Compliance records, Audit logs)



&#x09;	\* Archive storage



&#x09;	\* Lowest storage cost



&#x09;	\* Slow retrieval





**Lifecycle Example -**  



&#x09;		New Data → Standard 

&#x09;	

&#x09;		90 Days → Standard-IA 



&#x09;		1 Year → Glacier





**S3 Versioning**--



&#x09;	\* S3 Versioning keeps multiple versions of an object in a bucket, allowing recovery from accidental deletions or overwrites.



&#x09;	\* Maintain multiple versions of the same file.



&#x09;	\* Benefits:

&#x09;		- Recovery

&#x09;		- Backup

&#x09;		- Audit History

&#x09;		- Rollback Capability



**S3 Lifecycle policies** --



&#x09;	\* Policies to transition the objects(files) between storage classes or delete them automatically by defining the policies.



&#x09;	\* Benefits:

&#x09;		- Cost Optimization

&#x09;		- Automated Data Management



&#x09;	\* eg:- 2025 sales report iruku na athu first 6 months standard storage la irukum.

&#x09;	       After 6 months, Infrequent access ku pogum. 

&#x09;	       after 2 years, glacier ku pogum





**AWS CLI  -** 



&#x09;**\*** command line interface



&#x09;\* to interact with AWS directly from terminal



&#x09;\* Common Commands:



&#x09;	aws --version  -- to check AWS installed



&#x09;	aws s3 ls     -- list S3 bucket files



&#x09;	aws s3 cp file.csv s3://bucket-name   -- upload files to S3



&#x09;	aws s3 cp s3://bucket-name/file.csv .  -- download files from S3



&#x09;	aws s3 sync local\_folder s3://bucket-name  -- sync folders with S3



&#x09;\* Used for:

&#x09;	- Data Lakes

&#x09;	- S3 Uploads

&#x09;	- ETL Automation







* **Boto3**

&#x09;

&#x09;Official AWS SDK for Python.



&#x09;Access AWS services from Python.



&#x09;import boto3 -  To import boto3 in python



&#x09;Examples:

&#x09;- Upload files to S3

&#x09;- Download files from S3

&#x09;- Access DynamoDB

&#x09;- Trigger AWS services

&#x09;

