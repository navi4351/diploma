from django.db import models
 
class ContactPerson(models.Model):
    LastName = models.CharField(max_length=30)
    FirstName = models.CharField(max_length=30)
    Patronymic = models.CharField(max_length=30)
    Phone = models.SmallIntegerField()
    Email = models.CharField(max_length=50)
    Telegram = models.CharField(max_length=60)
    VK = models.CharField(max_length=60)
    def __str__(self):
      return self.LastName
 
class PlacingPerson (models.Model):
    LastName = models.CharField(max_length=30)
    FirstName = models.CharField(max_length=30)
    Patronymic = models.CharField(max_length=30)
    Phone = models.SmallIntegerField()
    def __str__(self):
      return self.LastName

class ProjectStatus (models.Model):
    Name = models.CharField(max_length=20)
    def __str__(self):
      return self.Name

class Area (models.Model):
    Name = models.CharField(max_length=20)

class Tag (models.Model):
    Name = models.CharField(max_length=20)

class TypeOfEvent (models.Model):
    Name = models.CharField(max_length=20)

class FormatOfEvent (models.Model):
    Name = models.CharField(max_length=20)

class EventLocation (models.Model):
    City = models.CharField(max_length=20)
    Street = models.CharField(max_length=20)
    House = models.SmallIntegerField()

class CompanyContact (models.Model):
    LastName = models.CharField(max_length=30)
    FirstName = models.CharField(max_length=30)
    Patronymic = models.CharField(max_length=30)
    Phone = models.SmallIntegerField()
    Email = models.CharField(max_length=20)
    Telegram = models.CharField(max_length=30)
    VK = models.CharField(max_length=30)

class Project (models.Model):
    Name = models.TextField()
    Objective = models.TextField()
    Description = models.TextField()
    CreationDate = models.DateField()
    Contact = models.ForeignKey(ContactPerson, on_delete=models.CASCADE)
    PlacingPerson = models.ForeignKey(PlacingPerson, on_delete=models.CASCADE)
    Status = models.ForeignKey(ProjectStatus, on_delete=models.CASCADE)

    def __str__(self):
        return self.Name

class Sponsor (models.Model):
    CompanyName = models.CharField(max_length=20)
    Contact = models.ForeignKey(CompanyContact, on_delete=models.CASCADE)

class Event (models.Model):
    Name = models.CharField(max_length=50)
    StartingDate = models.DateField()
    Type = models.ForeignKey(TypeOfEvent, on_delete=models.CASCADE)
    Format = models.ForeignKey(FormatOfEvent, on_delete=models.CASCADE)

class Role (models.Model):
    Name = models.CharField(max_length=20)

class ProjectActivities (models.Model):
    Project = models.ForeignKey(Project, on_delete=models.CASCADE)
    Event = models.ForeignKey(Event, on_delete=models.CASCADE)

class ProjectTag (models.Model):
    Project = models.ForeignKey(Project, on_delete=models.CASCADE)
    Tag = models.ForeignKey(Tag, on_delete=models.CASCADE)

class ProjectAreas (models.Model):
    Project = models.ForeignKey(Project, on_delete=models.CASCADE)
    Area = models.ForeignKey(Area, on_delete=models.CASCADE)

class Member (models.Model):
    LastName = models.CharField(max_length=30)
    FirstName = models.CharField(max_length=30)
    Patronymic = models.CharField(max_length=30)
    DateOfBirt = models.DateField()

class Membership (models.Model):
    Project = models.ForeignKey(Project, on_delete=models.CASCADE)
    Member = models.ForeignKey(Member, on_delete=models.CASCADE)
    Role = models.ForeignKey(Role, on_delete=models.CASCADE)
