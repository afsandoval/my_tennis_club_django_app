from django.http import HttpResponse
from django.template import loader
from .models import Member
from django.db.models import Q

def members(request):
  mymembers = Member.objects.all().values()
  template = loader.get_template('all_members.html')
  context = {
    'todos_miembros': mymembers,
  }
  return HttpResponse(template.render(context, request))

def details(request, id):
  mymember = Member.objects.get(id=id)
  template = loader.get_template('details.html')
  context = {
    'miembro': mymember,
  }
  return HttpResponse(template.render(context, request))

def main(request):
  template = loader.get_template('main.html')
  return HttpResponse(template.render())


def testing(request):
  template = loader.get_template('template.html')
  miembros = Member.objects.all().values()
  column_firstname = Member.objects.values_list('firstname')
  records_andres = Member.objects.filter(firstname='Andres').values()
  record_AND_andres_sandoval = Member.objects.filter(firstname='Andres', id=2).values()
  record_OR_andres_maria= Member.objects.filter(Q(firstname='Andres') | Q(firstname='Maria')).values()
  record_like_start_L = Member.objects.filter(firstname__istartswith='L').values()
  record_like_ends_s= Member.objects.filter(firstname__iendswith='s').values()
  record_like_contains_ez= Member.objects.filter(lastname__icontains='ez').values()
  order_by_asc= Member.objects.all().order_by('firstname').values()
  order_by_desc= Member.objects.all().order_by('-firstname').values()
  
  context = {
    'fruits': ['Apple', 'Banana', 'Cherry'],
    'miembros': miembros,
    'column_firstname': column_firstname,
    'records_andres': records_andres,
    'record_AND_andres_sandoval': record_AND_andres_sandoval,
    "record_OR_andres_maria": record_OR_andres_maria,
    'record_like_start_L': record_like_start_L,
    'record_like_ends_s': record_like_ends_s,
    'record_like_contains_ez': record_like_contains_ez,
    'order_by_asc': order_by_asc,
    'order_by_desc': order_by_desc,
  }
  return HttpResponse(template.render(context, request))