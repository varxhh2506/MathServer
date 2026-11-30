from django.shortcuts import render
def Churnrate(request):
    l = float(request.POST.get('lost','0'))
    i = float(request.POST.get('initial','0'))
    Churnrate = (l/i) * 100 if request.method == 'POST' else 0
    print("l=",l)
    print("i=",i)
    print("Churnrate=",Churnrate)
    
    return render(
        request,
        'mathapp/math.html',
        {'i':i,'l':l,'Churnrate':Churnrate}
        )

