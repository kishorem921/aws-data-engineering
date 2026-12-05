employee = {
    "id" : 101,
    "Name" : "Kishore",
    "Role" : "Data Engineer",
    "Address" : {
        "Street" :  "Valasai Street",
        "Village" : "Thangachimadam",
        "City" : "Rameswaram"
    },
    "Skills" : {
        "Programming Language" : "Python",
        "Cloud" : "AWS"
    }
}

print(employee)

print(employee["Address"]["City"])

print(employee["Skills"]["Programming Language"])

print(employee["Skills"]["Cloud"])
