from django.shortcuts import render

# Create your views here.

def whoamI(request):
	student = {
		'school': '台北商業大學',
		'department': '五專資管科',
		'student_id': '11256033',
		'name': '林冠益',
	}
	return render(request, 'whoamI.html', student)