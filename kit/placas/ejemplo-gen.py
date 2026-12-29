import json
L=[]
def a(id,tipo,color,**k): L.append(dict(id=id,tipo=tipo,color=color,**k))
i=lambda n:f"img/{n}.jpg"
# A 30/12
a("a01","foto","manteca",imagen=i(1),l1="Esto no entra",l2="en tu 2027",bajada="Lo que se va y lo que se queda en tu negocio",pie="Deslizá →")
for n,(c,v,q) in enumerate([("rosa","Contestar «info por privado»","El precio, a la vista"),("lavanda","La clave pegada en el monitor","Verificación en dos pasos"),("verde","«Después hago la copia»","Copia de seguridad automática"),("celeste","Pedidos anotados en papelitos","Todos los pedidos en un solo lugar")],2):
    a(f"a0{n}","par",c,va=v,queda=q)
a("a06","interior","manteca",titulo="¿Qué dejás vos en 2026?",texto="Contanos en los comentarios y mandáselo a tu socio.",pie="www.nubilait.com",t=104)
# toast
a("anio-nuevo","foto","manteca",imagen=i(31),l1="Feliz",l2="2027",t2=230,bajada="Gracias por elegirnos. ¡Vamos por más!")
# B 2/1
a("b01","pastel","verde",imagen=i(4),l1="Revisá esto antes",l2="de irte a la playa",bajada="4 cosas que te arruinan las vacaciones",pie="Deslizá →")
for n,(c,t,x) in enumerate([("celeste","¿Cuándo vence tu dominio?","Si nadie lo renueva, tu web y tus mails dejan de andar. Anotá la fecha."),("rosa","Cambiá la clave de tu mail","Con ese mail se recuperan casi todas tus otras cuentas."),("lavanda","Sacá los accesos viejos","Ex empleados, agencias, la compu del local. Mirá quién entra a tus redes."),("manteca","Escribite a vos mismo","Completá el formulario de tu web y fijate si te llega.")],1):
    a(f"b0{n+1}","interior",c,n=str(n),titulo=t,texto=x)
a("b06","interior","verde",titulo="Guardalo y hacelo hoy",texto="Y si algo no te cierra, escribinos.",pie="www.nubilait.com",t=108)
# C 3/1
a("c01","foto","celeste",imagen=i(3),l1="WhatsApp cambió",l2="y no te avisó",bajada="Qué es el cifrado poscuántico, en fácil",pie="Deslizá →")
for n,(c,t,x,f) in enumerate([("celeste","¿Qué pasó?","WhatsApp empezó a sumar una protección nueva a los chats de a dos: el cifrado poscuántico.","Fuente: Meta, 21/12/2026"),("lavanda","¿Para qué sirve?","Para que una computadora cuántica del futuro no pueda leer mensajes que alguien guarde hoy.",""),("verde","¿Tenés que hacer algo?","No. Se activa sola y va llegando de a poco.",""),("rosa","¿Te cuida de las estafas?","No. Si pasás tu código de 6 números, entran igual.","")],2):
    a(f"c0{n}","interior",c,titulo=t,texto=x,fuente=f)
a("c06","interior","manteca",titulo="Lo que sí podés hacer hoy",texto="Activá la verificación en dos pasos: Ajustes, Cuenta, Verificación en dos pasos.",pie="www.nubilait.com")
# publicidades
a("v01","foto","celeste",imagen=i(32),l1="Un año entero",l2="por $42.000",bajada="Hosting Personal, con pago anual")
a("v02","pastel","rosa",imagen=i(33),l1="Los Reyes",l2="no hacen webs",bajada="Nosotros sí: pedí la tuya")
a("v03","foto","verde",imagen=i(34),l1="Menos tareas,",l2="más enero",bajada="Automatizamos lo que repetís todos los días")
# TikTok fotos
T=dict(alto=1920)
a("e2-1","foto","manteca",imagen=i(35),l1="Si tu clave está acá,",l2="cambiala ya",sobria=1,**T)
for n,(c,t,x) in enumerate([("celeste","123456","La primera que prueban todos."),("rosa","Tu nombre + 2026","Tu nombre está en tu perfil. El año, en el calendario."),("verde","boca2026 river2026","Tu equipo también lo sabe todo el mundo."),("lavanda","La misma en todos lados","Si se filtra una, se filtran todas.")],2):
    a(f"e2-{n}","interior",c,titulo=t,texto=x,t=112,**T)
a("e2-6","interior","manteca",titulo="Usá 4 palabras al azar",texto="Tipo «mate tuerca nube lunes». Pero inventá las tuyas.<br><br>@nubilait",t=112,**T)
a("e3-1","foto","rosa",imagen=i(36),l1="¿Esta tienda",l2="es trucha?",sobria=1,**T)
for n,(c,t,x) in enumerate([("manteca","Todo al 80 %","Y justo quedan 2 unidades. Siempre."),("celeste","Solo por transferencia","Con tarjeta podés reclamar. Así, es mucho más difícil."),("lavanda","La dirección es rara","Leela letra por letra: a veces cambia una sola."),("verde","No dice quién vende","Ni CUIT, ni dirección, ni a dónde reclamar.")],2):
    a(f"e3-{n}","interior",c,n=str(n-1),titulo=t,texto=x,t=108,**T)
a("e3-6","interior","rosa",titulo="¿Cumple dos? No compres",texto="Mandáselo a quien compra todo por Instagram.<br><br>@nubilait",t=112,**T)
# feriados
F=[("0208-carnaval","pastel","rosa",11,"¡Feliz","Carnaval!","Que descanses y te diviertas",0),
("0324-memoria","pastel","celeste",12,"Memoria,","verdad y justicia","24 de marzo",1),
("0326-semana-santa","pastel","verde",13,"Buena","Semana Santa","Te deseamos unos días en paz",1),
("0402-malvinas","pastel","celeste",14,"Honramos a","los veteranos","2 de abril · Veteranos y Caídos en Malvinas",1),
("0501-trabajador","pastel","manteca",15,"Feliz día a","quienes trabajan","1 de mayo · Día del Trabajador",0),
("0525-mayo","pastel","celeste",16,"Feliz 25","de Mayo","Día de la Revolución de Mayo",0),
("0620-bandera","foto","celeste",17,"Feliz día","de la Bandera","20 de junio · Manuel Belgrano",0),
("0621-guemes","pastel","rosa",18,"Recordamos","a Güemes","Héroe de la Independencia",1),
("0709-independencia","pastel","celeste",19,"Feliz 9","de Julio","Día de la Independencia",0),
("0816-san-martin","foto","celeste",20,"Recordamos","a San Martín","El hombre que cruzó los Andes",1),
("1011-diversidad","pastel","lavanda",21,"Distintos hilos,","un mismo tejido","Día del Respeto a la Diversidad Cultural",0),
("1120-soberania","pastel","verde",22,"Día de la","Soberanía","20 de noviembre · Vuelta de Obligado",0),
("1208-arbolito","pastel","verde",23,"Hoy se arma","el arbolito","Feliz 8 de diciembre",0),
("1225-navidad","pastel","manteca",24,"Feliz","Navidad","Que la pases con los tuyos",0)]
for id,t,c,n,l1,l2,b,s in F: a("f-"+id,t,c,imagen=i(n),l1=l1,l2=l2,bajada=b,sobria=s,tapa=int(id.startswith("1225")))
# historias de aviso (portadas de reel las baja del repo)
for id,c,p,l1,l2,hp in [("h-a","celeste","a01.jpg","Nuevo carrusel","¿qué dejás?",925),("h-b","rosa","b01.jpg","Antes de irte","leé esto",925),("h-c","manteca","c01.jpg","Nuevo carrusel","¿lo sabías?",925),("h-r1","rosa","r-alquiler.jpg","Nuevo reel","ojo con esto",950),("h-r2","celeste","r-web-amigo.jpg","Nuevo reel","¿te pasó?",950)]:
    a(id,"historia",c,portada=p,l1=l1,l2=l2,hp=hp)
json.dump(L,open("piezas.json","w"),ensure_ascii=False); print(len(L))
