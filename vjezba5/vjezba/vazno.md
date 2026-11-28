graph = {'a': {'b', 'c'},
'b': {'a', 'c', 'd'},
'c': {'a', 'b', 'd'},
'd': {'b', 'c', 'e'},
'e': {'d'}}

**susjedi:** graph['b'] je {'a', 'c', 'd'}

**stupanj vrha:** len(graph[v])


**šetnja:** niz vrhova u kojem su svaka dva uzastopna vrha susjedna

* duljina je broj bridova
* vrhovi i bridovi se mogu ponavljati
* zatvorena ako završava u vrhu u kojem počinje
* šetnja je označena npr. **['a', 'b', 'c', 'd']**

paziti na usmjerene grafove, oni obavezno idu u smjeru brida!


**staza:** šetnja u kojoj su svi bridovi različiti, ali vrhovi se mogu ponavljati

**put:** šetnja u kojoj su svi vrhovi različiti pa čak i svi bridovi


**ciklus:** zatvorena šetnja duljine barem 3 u kojoj su svi vrhovi različiti. osim prvog i zadnjeg

* osim u usmjerenom gdje može biti duljina 2: npr. u -> v ->u



**povezan graf:** - samo ako za svaka dva vrha u i v postoji put od u do v

**komponentna povezanost:** povezan skup vrhova koji se ne može proširiti: dodavanjem bilo kojeg drugog vrha skup postaje nepovezan

- npr. u grafu hrvatskih cesta otoci bez mosta su zaseban skup

**jako povezan:** ako postoji od: u -> v i od v -> u

**slabo povezan**: kad se zanemare smjerovi brida


**najkraći put:** put s najmanjim brojem bridova (može ih bit više)

**udaljenost:** duljina najkračeg puta

**dijametar:** najdulji od najkraćih putova


**stablo:** povezan graf bez ciklusa

* jedinstveni put od u -> v
* ako dodamo brid između postojećih krajeva, zatvara **ciklus**

**šuma:** graf bez ciklusa (ne nužno povezan)

* najčešće nastaje ako se stablo raspadne (izbaci jedan brid - **rezni brid**)

**listovi**: zadnji vrhovi stupnja 1 (na stablu najdodnji)

**rezni brid:** samo ako ne leži ni na jednom ciklusu 

* u stablu je svaki brid rezni


**razapinjuče stablo:** 

* izbaciti sve bridove a da opet povežemo sve n vrhove i ne napravimo nijedan ciklus
* broj bridova je n - 1
* **minimalno razapinjuče -** sa najmanjim zbrojem težina


**bfs:** (pretraga u širinu)

* prvo svi susjedi, zatim njihovi susjedi (layer by layer)
* red (FIFO)
* u redu su uvijek vrhovi udaljenosti d i d+1, a prvi koji je došao, on i izlazi
* najkraći put

**dfs:** (pretraga u dubinu)

* ići što dalje, a vratit se korak na zadnju koja je došla tek kada se ne može
* stog (LIFO)
* u stogu se zadnji koji je ušao obrađuje, a kada nema više mogućnosti se izbaci npr. [4,3,2,1] i 1 nema dalje mogučnosti onda se iz stoga poziva miće 1 i ide: [4,3,2, i onda idući od 2]
* graf ima ciklus samo ako DFS nađe povratni brid
