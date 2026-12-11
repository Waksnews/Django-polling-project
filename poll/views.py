from django.shortcuts import render,get_object_or_404,redirect
from .models import Poll,Choice
from .forms import VoteForm
# Create your views here.

def home(request):
    polls=Poll.objects.filter(is_active=True).order_by('-created_at')

    return render(request,'polls/home.html',{
        'all_polls':polls
    })

def poll_detail(request,poll_id):

    single_poll=get_object_or_404(Poll,id=poll_id)


    return render(request,'polls/poll_detail.html',{
        'poll':single_poll
    })

def results(request,poll_id):
    single_poll=get_object_or_404(Poll,id=poll_id)

    return render(request,'polls/results.html',{
        'poll':single_poll

    })

def vote(request, poll_id):

    poll = get_object_or_404(Poll, id=poll_id)
    vote_poll = request.session.get('vote_poll', [])

    if poll_id in vote_poll:
        return redirect('results', poll_id=poll.id)

    if request.method == 'POST':
        form = VoteForm(request.POST, poll=poll)

        if form.is_valid():
            selected_choice = form.cleaned_data['choice']
            selected_choice.votes += 1
            selected_choice.save()

            vote_poll.append(poll_id)
            request.session['vote_poll'] = vote_poll

            return redirect('results', poll_id=poll.id)

    else:
        form = VoteForm(poll=poll)

    return render(request, 'polls/poll_detail.html', {
        'poll': poll,
        'form': form
    })
