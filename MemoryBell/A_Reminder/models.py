from django.db import models

# Create your models here.
class Memory(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    content = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to='images/', null=True,blank=True)
    date = models.DateTimeField(auto_now_add=True)
    email = models.EmailField(null=True, blank=True)
    reminder_date = models.DateTimeField(null=True, blank=True)
    reminder_time = models.TimeField(null=True,blank=True)
    reminder = models.BooleanField(default=False)
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)

    # this is the string representation
    # what to dispaly after quering a memory
    def __str__(self):
        return f'{self.title}'
    
    # this will return the string representation of the memory
    def get_memory(self):
        return f'{self.title} - {self.content}'
    
    # this will return the string representation of the memory
    def get_reminder(self):
        return f'{self.reminder_date} - {self.reminder_time}'
    
    # this will return the string representation of the memory
    def get_email(self):
        return f'{self.email}'
    
    # this will return the string representation of the memory
    def get_image(self):
        return f'{self.image}'
    