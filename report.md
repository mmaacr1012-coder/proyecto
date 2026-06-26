# Gestor de Eventos
## Introduccion 
Este proyecto tiene como objetivo la gestión de eventos en un centro de recreación.
Decidí trabajar con **streamlit** para su realización dado que es simple, elegante 
e intuitivo de utilizar. En la sección **Home**, que aparece una vez iniciado el
programa se le da al usuario una breve explicación del funcionamiento del proyecto. 
El proyecto posee tres funciones principales: 
- **Crear Eventos y guardarlos en una lista**
- **Añadir Recursos**
- **Cargar una lista de eventos y consultarla**
Cada una accesible mediante su sección correspondiente, las cuales explicaré por
separado.

## Agregar Eventos
En esta sección el usuario puede diseñar un evento para agregar a la "base de datos"
siguiendo una secuencia de pasos que inician con introducir el nombre del evento.
En este primer paso la única condición que se verifica es que el nombre no sea algo
como un espacio en blanco, siempre y cuando no existan conflictos en cuanto a los
recursos de dos proyectos diferentes, no importa que compartan el mismo nombre.
Posteriormente debes introducir durante que tiempo va a estar llevándose a cabo el
evento, para eso debes seleccionar la fecha de inicio y de finalización. Al hacerlo
se verifica si es una fecha válida, o sea, que el evento termine después de haber
iniciado. Introducida la fecha aparecerán varias *tags* con los nombres de los 
recursos que posee el centro de recreación para que el usuario realice una selección
múltiple. Existen dos tipos de recursos, los recursos propios del centro de recreación
(se encontraban en la "base de datos" desde un principio) y los recursos introducidos
por el usuario. La única diferencia entre ambos es que los recursos propios del 
centro de recreación poseen sus compatibilidades guardadas dentro del propio
código del programa, con mensajes de advertencia específicos, mientras que las de
los recursos introducidos por el usuario se almacenan dentro de la bas de datos. 
Cada recurso posee un nombre, cantidad, hora de apertura/comienza a trabajar,
y hora en la que cierra/termina de trabajar, así como especificaciones sobre su 
compatibilidad con otros recursos. A medida que los vayas escogiendo el programa
revisará que no existan problemas de compatibilidad entre ellos, que las fechas establecidas
estén dentro de sus horarios de funcionamiento, y que en el tiempo en el que vaya a
transcurrir el evento queden copias del recurso disponible. En caso de existir algun,
conflicto se mostrará una advertencia especificando el caso. Una vez el programa verifique
que toda la información introducida es válida aparecerá la opción de guardar el evento.
Es importante conocer que si no se cargó previamente la "base de datos" (Al comienzo de 
la sección aparece la opción cargar eventos), al guardar un evento sobreescribirá la 
"base de datos" con una que solo contiene el evento creado. En caso de que haya 
cargado alguna "base de datos" previamente, se verifica que no exista otro evento
exactamente igual al que se va a guardar y posteriormente se guarda en la "base de datos".
Resaltar que dado que por como funciona streamlit, cada vez que se introduce o cambia
información, el programa verifica la válidez de todos los datos nuevamente, evitando así
que el usuario intente "engañar" al programa y forzar un evento con datos erroneos.

## Lista de Eventos
Esta sección tiene como próposito consultar los eventos cargados en la "base de datos",
en caso de no haber cargado ninguna "base de datos" aparecerá un mensaje que así lo
indique.

## Recursos
En esta sección el usuario puede visualizar las propiedades de todos los recursos con
los que cuenta el centro de recreación. Destacar que pese a que tanto los recursos como
los eventos se encuentren en la misma "base de datos" los recursos se cargan al ejecutar
el programa independientemente de los eventos. En esta sección, además, existe la opción
**Agregar recurso** en la que el usuario puede crear un recurso con todas sus características.

