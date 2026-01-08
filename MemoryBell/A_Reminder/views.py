from django.shortcuts import render, redirect 
from django.http import HttpResponse

from .models import Memory
from .forms import EditMemoryForm

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'A_Reminder/signup.html', {'form': form})

# View for listing all the memories
def home(request):
    A_Reminder = Memory.objects.all()
    context = {'A_Reminder': A_Reminder}
    return render(request, 'A_Reminder/home.html', context)

# View for viewing a single memory
def memory_detail(request, id):
    recall = Memory.objects.get(pk=id)
    context = {'recall': recall}
    return render(request, 'A_Reminder/memory-detail.html', context)

# View for adding a memory
def add_memory(request):
    if request.method == 'POST':
        form = EditMemoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = EditMemoryForm()
    return render(request, 'A_Reminder/add-memory.html', {'form': form})

# View for editing a memory
def edit_memory(request, id):
    recall = Memory.objects.get(pk=id)
    form = EditMemoryForm(instance=recall)
    if request.method == 'POST':
        form = EditMemoryForm(request.POST, request.FILES, instance=recall)
        if form.is_valid():
            form.save()
            return redirect('home')
    # else:
    #     form = EditMemoryForm(instance=recall)
    context = {'form': form}
    return render(request, 'A_Reminder/update-memory.html', context)

# View for deleting a memory
def delete_memory(request, id):
    recall = Memory.objects.get(pk=id)
    if request.method == 'POST':
        recall.delete()
        return redirect('home')
    context = {'recall': recall}
    return render(request, 'A_Reminder/delete-memory.html', context)

# # View for sending a reminder (uncomment and adjust as needed)
# from django.utils import timezone
# from django.core.mail import send_mail
# def send_reminder(request, id):
#     memory = get_object_or_404(Memory, pk=id)
#     if memory.reminder:
#         if memory.reminder_date < timezone.now():
#             send_mail(
#                 'A Reminder for your memory',
#                 f'Here is a reminder for your memory: {memory.title} - {memory.content}',
#                 'your_email@gmail.com',
#                 [memory.email],
#                 fail_silently=False,
#             )
#             return HttpResponse('A Reminder sent successfully')
#         else:
#             return HttpResponse('A Reminder date and time is in the past')
#     else:
#         return HttpResponse('A Reminder is not set')