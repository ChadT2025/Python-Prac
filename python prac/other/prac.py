import csv  #imports libray

# with open('file.csv', 'r')as csv_file:  #standard call
#     csv_reader = csv.reader(csv_file)  #setting and storing in a variable

#     next(csv_reader) #skips 1st row

#     for line in csv_reader: #prints each line
#         print(line)

# with open('file.csv', 'r')as csv_file:
#     csv_reader = csv.reader(csv_file)

#     with open('new_file.csv', 'w')as new_file:
#         csv_writer = csv.writer(new_file, delimiter='-')


#         for item in csv_reader:
#          csv_writer.writerow(item)


# with open('file.csv', 'r')as csv_file:
#     csv_reader = csv.reader(csv_file)

#     with open('new_file.cvs', 'w')as new_file:
#         csv_writer = csv.writer(new_file, delimiter='\t')

#         for item in csv_reader:
#             csv_writer.writerow(item)

# with open('file.csv', 'r')as csv_file:
#     csv_reader = csv.DictReader(csv_file)

#     for item in csv_reader:
#         print(item['email']) #uses email key

#with open('file.csv', 'r')as csv_file:
    #csv_reader = csv.DictReader(csv_file)

    # with open('new_file.csv', 'w')as new_file:
    #     fieldnames = ['name', 'surname','email']

    #     csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames, delimiter='\t')

    #     csv_writer.writeheader()

    #     for item in csv_reader:
    #         csv_writer.writerow(item)


# with open('file.csv', 'r')as csv_file:
#     csv_reader = csv.DictReader(csv_file)

#     with open('new_file.csv', 'w')as new_file:
#         filenames = ['name', 'surname']

#         csv_writer = csv.DictWriter(new_file, fieldnames=filenames, delimiter='-')  

#         csv_writer.writeheader()

#         for item in csv_reader:
#             del item['email']
#             csv_writer.writerow(item)
#             print(item['surname'])



# with open('file.csv','r')as csv_file:
#     csv_reader = csv.reader(csv_file)

#     for item in csv_reader:
#         print(item)

# with open('file.csv', 'r') as csv_file:
#     csv_reader = csv.reader(csv_file)

#     with open('new_file.csv', 'w')as new_file:
#         csv_writer = csv.writer(new_file, delimiter='-')

#         for item in csv_reader:
#             csv_writer.writerow(item)


# with open('file.csv', 'r')as csv_file:
#     csv_reader = csv.DictReader(csv_file)

#     for item in csv_reader:
#         print(item['email'])

with open('file.csv', 'r')as csv_file:
    csv_reader = csv.DictReader(csv_file)

    fieldnames = ['name', 'surname']

    with open('new_file.csv', 'w')as new_file:
        csv_writer = csv.DictWriter(new_file, fieldnames=fieldnames, delimiter='\t')

        csv_writer.writeheader()

        for item in csv_reader:
            del item['email']
            
            csv_writer.writerow(item)

            print(item)



