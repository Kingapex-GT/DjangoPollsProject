from django.shortcuts import render, get_object_or_404, redirect
from .models import Question, Choice

def survey_view(request, question_id):
    # This gets the question based on the number in the URL (e.g., /survey/2/)
    question = get_object_or_404(Question, pk=question_id)
    
    # Initialize the "memory" list in the user's browser session
    if 'survey_history' not in request.session:
        request.session['survey_history'] = []

    if request.method == "POST":
        choice_id = request.POST.get('choice')
        if choice_id:
            selected_choice = question.choice_set.get(pk=choice_id)
            
            # 1. Save answer to database (total votes)
            selected_choice.votes += 1
            selected_choice.save()
            
            # 2. Save answer to memory (personal history)
            history = request.session['survey_history']
            history.append({
                'question': question.question_text,
                'answer': selected_choice.choice_text
            })
            request.session['survey_history'] = history

            # 3. INTERACT: Go to the next question if you linked it in Admin
            if selected_choice.next_question:
                return redirect('survey_view', question_id=selected_choice.next_question.id)
            else:
                # If no more questions, show the final summary
                return render(request, 'polls/summary.html', {'history': request.session['survey_history']})

    return render(request, 'polls/survey_question.html', {'question': question})