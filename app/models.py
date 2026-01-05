from django.db import models

# Create your models here.
class Dept(models.Model):
    DEPTNO=models.IntegerField(primary_key=True)
    DNAME=models.CharField(max_length=100)
    LOC=models.CharField(max_length=100)

    def __str__(self):
        return str(self.DEPTNO)+self.DNAME
    

class Emp(models.Model):
    EMPNO=models.IntegerField(primary_key=True)
    ENAME=models.CharField(max_length=100)
    JOB=models.CharField(max_length=100)
    HIREDATE=models.DateField()
    MGR=models.ForeignKey('self',on_delete=models.SET_NULL,null=True,blank=True)
    COMM=models.DecimalField(max_digits=10, decimal_places=2,null=True,blank=True)
    SAL=models.DecimalField(max_digits=10, decimal_places=2)
    DEPTNO=models.ForeignKey(Dept,on_delete=models.CASCADE)

    def __str__(self):
        return self.ENAME

