from django.shortcuts import render

# Create your views here.
from app.models import *
from django.db.models import Prefetch,  Q,Avg,Sum,Max,Min,Count
from django.db.models.functions import Length


def EmpToDeptJoin(request):

    QLEDO=Emp.objects.all().select_related('DEPTNO')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(JOB='president')                                                                                                       
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(SAL__gt=1000000)
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(DEPTNO__LOC='banglore')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(DEPTNO__DNAME='sales')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(DEPTNO__DEPTNO=10)
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(EMPNO=4444)
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(ENAME='ram')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(COMM__gt=200)
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(JOB='manager')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(ENAME__startswith='s')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(ENAME__endswith='a')
    QLEDO=Emp.objects.all().select_related('DEPTNO').filter(ENAME__contains='e')
    QLEDO=Emp.objects.all().select_related('DEPTNO')


   
    print(Emp.objects.values()) 
    print(Emp.objects.values('ENAME', 'SAL'))
    print(Emp.objects.values_list('ENAME', 'SAL'))
    print(Emp.objects.values_list('ENAME', 'SAL').filter(SAL__gt=300000))
    print(Emp.objects.aggregate(Avg('SAL'),Max('SAL'),Min('SAL')))
    print(Emp.objects.aggregate(avgs=Avg('SAL')))
    print(Emp.objects.aggregate(avgs=Avg('SAL'))['avgs'])

    print(Emp.objects.values('DEPTNO').annotate(Avg('SAL')))
    print(Emp.objects.filter(DEPTNO=10).aggregate(avgs=Avg('SAL')))
    avgs=Emp.objects.filter(DEPTNO=10).aggregate(avgs=Avg('SAL'))['avgs']
    QLEDO=Emp.objects.filter(SAL__gt=avgs).select_related('DEPTNO')
    QLEDO=Emp.objects.all().select_related('DEPTNO')
    print(Emp.objects.annotate(length=Length('ENAME')).filter(length=4))
    print(Emp.objects.annotate(length=Length('JOB')).filter(length=5))
    print(Emp.objects.select_related('DEPTNO').annotate(length=Length('ENAME')).filter(length=5))


    

    d={'QLEDO':QLEDO}
    return render(request,'EmpToDeptJoin.html',d)

def EmpToMgr(request):
    QLEMO=Emp.objects.all().select_related('MGR')
    QLEMO=Emp.objects.all().select_related('MGR').filter(ENAME='sita')
    QLEMO=Emp.objects.all().select_related('MGR').filter(MGR__ENAME='sita')
    QLEMO=Emp.objects.all().select_related('MGR').filter(MGR__EMPNO=3333)
    QLEMO=Emp.objects.all().select_related('MGR').filter(MGR__JOB='president')
    QLEMO=Emp.objects.all().select_related('MGR').filter(EMPNO=2222)
    QLEMO=Emp.objects.all().select_related('MGR').filter(JOB='CEO')
    QLEMO=Emp.objects.all().select_related('MGR').filter(ENAME__startswith='s')
    QLEMO=Emp.objects.all().select_related('MGR').filter(ENAME__endswith='m')
    QLEMO=Emp.objects.all().select_related('MGR').filter(ENAME__contains='i')
  
    d={'QLEMO':QLEMO}
    return render(request,'EmpToMgr.html',d)

def EmpToDeptToMgr(request):
    QLEDMO=Emp.objects.all().select_related('DEPTNO','MGR')
    QLEDMO=Emp.objects.all().select_related('DEPTNO','MGR').filter(ENAME='sneha')
    QLEDMO=Emp.objects.all().select_related('DEPTNO','MGR').filter(EMPNO='1111')
    QLEDMO=Emp.objects.all().select_related('DEPTNO','MGR').filter(DEPTNO__DNAME='operations')
    QLEDMO=Emp.objects.all().select_related('DEPTNO','MGR').filter(MGR__isnull=True)
    QLEDMO=Emp.objects.all().select_related('DEPTNO','MGR').filter(MGR__ENAME='ram')
    
    



    


    d={'QLEDMO':QLEDMO}
    return render(request,'EmpToDeptToMgr.html',d)


def DeptToEmpPFR(request):
    QLDEO=Dept.objects.all().prefetch_related('emp_set')
    QLDEO=Dept.objects.all().prefetch_related('emp_set').filter(DNAME='Sales')
    QLDEO=Dept.objects.all().prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(ENAME='sneha')))
    QLDEO=Dept.objects.all().prefetch_related('emp_set').filter(DNAME__startswith='o')
    QLDEO=Dept.objects.all().prefetch_related('emp_set').filter(LOC__startswith='b')
    QLDEO=Dept.objects.all().prefetch_related('emp_set').filter(LOC='pune')
    QLDEO=Dept.objects.all().prefetch_related('emp_set').filter(DEPTNO__in=[10,30])
    QLDEO=Dept.objects.all().prefetch_related('emp_set').filter()

    




    d={'QLDEO':QLDEO}
    return render(request,'DeptToEmpPFR.html',d)


 
  