from django.shortcuts import render

# Create your views here.
def gugudan(request, dan):
  result = []

  for i in range(1,10):
    result.append(f"{dan} x {i} = {dan * i}")

  return render(request, 'gugu/gugudan.html', {
    'dan': dan,
    'result': result
  })