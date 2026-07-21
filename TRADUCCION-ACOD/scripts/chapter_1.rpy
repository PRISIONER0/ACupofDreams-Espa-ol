        # =========================================
# CUSTOM SCREENS
# =========================================

screen warning_message():

    frame:
        xalign 0.5
        yalign 0.45

        background "#111111cc"
        padding (60, 30)

        text "{i}\"No salgas de casa!\"{/i}":
            size 42
            color "#ffffff"
            outlines [(2, "#000000", 0, 0)]
            text_align 0.5


# =========================================
# TRANSFORMS
# =========================================

transform chapter_title:
    xalign 0.5
    yalign 0.5
    alpha 0.0
    zoom 0.85

    easein 0.5 alpha 1.0 zoom 1.0
    pause 1.8
    easeout 0.5 alpha 0.0 zoom 1.05


transform character_left: 
    xalign 0.20 
    yalign 1.0 
    zoom 0.70 
    easein 0.3 xalign 0.25 

transform character_left2: 
    xalign 0.10 
    yalign -200
    zoom 0.70 

transform character_right: 
    xalign 0.80 
    yalign 1.0 
    zoom 0.70 
    easein 0.3 xalign 0.75 

transform character_center: 
    xalign 0.5 
    yalign 1.0 
    zoom 0.70 
    easein 0.3


# =========================================
# CHAPTER 1
# =========================================

label chapter_1:
    window hide
    scene black
    play music music_cafe fadein 1.0
    
    show text Text(
        "Demo traducida por PRISIONER0",
        size=70,
        text_align=0.5,
        color="#ffffff",
        outlines=[(4, "#000000cc", 0, 0)]
    ) at chapter_title
    window hide
    pause 3.0

    scene cafe_day with fade
    show ana_work_normal at character_center

    python:
        player_name = renpy.input("Antes de iniciar, ¿como deberia nombrarle?")
        player_name = player_name.strip()

        if not player_name:
            player_name = "Ana"

    "[player_name] estaba, como de costumbre, en la cafetería del centro donde trabajaba."

    "Las cálidas luces, la música suave y el aroma a café recién hecho inundaban la cafetería." 

    play sound "audio/making_coffee.mp3"

    "Durante su turno, observaba con atención cómo funcionaba todo, ya que su mayor sueño era tener algún día su propia cafetería."

    hide ana_work_normal with dissolve
    show ana_work_happy at character_center
    
    a "Este sitio es realmente increíble..."

    play sound "audio/bell.mp3"

    "Había pasado más de un año desde que [player_name] empezara a trabajar en Latte, la cafetería más popular del barrio."

    "[player_name] Se disponía a marcharse por esa noche..."

    menu:
        "Hablar con el ultimo cliente":
            jump talk_customer

        "Marcharse":
            jump leave_now


# =========================================
# CHOICE - CUSTOMER
# =========================================

label talk_customer:

    a "¡Hola! ¿Qué tal te ha ido hoy? ¿Has tenido ocasión de probar nuestro nuevo menú?"

    c "¡Genial, como siempre! ¿Ya te vas?"

    a "Sí. La cafetería cierra dentro de media hora más o menos, pero he acordado salir un poco antes hoy."

    a "Voy a recoger mis cosas antes de irme."

    show james_work_normal at character_left2 with dissolve

    j "No te preocupes, [player_name]. Yo me encargaré de todo aquí"

    c "Gracias. Que pases buena noche."

    a "Tú también. ¡Cuídate!"

    a "Gracias, James"

    hide james_work_normal with dissolve

jump heading_home


label leave_now:

    a "(Debería darme prisa... Todavía tengo que pasar por la panadería.)"

    show james_work_normal at character_left2 with dissolve

    j "¡Adiós, [player_name]!"

    a "¡Hasta mañana!"

    hide james_work_normal with dissolve

    jump heading_home


# =========================================
# HOME
# =========================================

label heading_home:

    scene street_night with fade

    "Era el cumpleaños de Stacy, la mejor amiga de [player_name]."

    "Antes de volver a casa, pasó por una pastelería para comprar una tarta"

    scene house_night with fade

    play music music_house fadein 1.0

    show friend_house_normal at character_left with dissolve
    show ana_work_normal at character_right with dissolve

    s "¡Por fin estás aquí!"

    s "Apenas me has dirigido la palabra en todo el día. Solo ese mensaje raro de esta tarde."

    hide ana_work_normal 
    hide friend_house_normal 

    play sound "audio/message.mp3"

    show screen warning_message

    pause 3

    hide screen warning_message

    show ana_work_happy at character_right with dissolve
    show friend_house_normal at character_left with dissolve

    a "Jaja, es cierto"

    a "¡De hecho, estaba organizando una pequeña fiesta de cumpleaños para ti!"

    hide friend_house_normal with dissolve
    show friend_house_happy at character_left with dissolve

    s "¿En serio? ¡Qué maravilla! Eres un/a gran amigo/a"

    a "Aquí tienes tu tarta"

    s "¡Tarta de fresa! ¡Mi favorita!"

    window hide
    show cg1 with dissolve
    $ cg_1_unlocked = True
    pause
    hide cg1 with dissolve
    window show

    hide friend_house_happy 
    show friend_house_normal at character_left 

    s "Bueno, ¿qué tal tu día? ¿Estaba Mary hoy por allí?"

    hide ana_work_happy 

    show ana_work_normal at character_right 

    "La cafetería donde trabajaba [player_name] era de Mary, una joven ambiciosa que también era su amiga."

    a "No. Debe de estar ocupada."

    a "Casi nunca se deja ver por allí.."

    s "O quizá simplemente no le importa..."

    s "Ya sabes que no me cae muy bien"

    a "A veces puede ser un poco arrogante, pero no es mala persona"

    s "Cierto."

    s "Fue ella quien te dio la oportunidad de trabajar allí..."

    hide ana_work_normal with dissolve

    show ana_house_normal at character_right with dissolve

    "Después de comerse casi todo el pastel juntas, pasaron la noche viendo su serie favorita."

    "Convivir les funcionó sorprendentemente bien."

    "Compartían gastos, preocupaciones... y a veces incluso sus responsabilidades"

    a "Me voy a dormir. Buenas noches."

    s "¡Buenas noches!"

    hide stacy with dissolve
    hide ana with dissolve

    scene black with fade

    "[player_name] rezó antes de dormirse."

    "Y, como todas las noches, pensó en su mayor sueño."
    
    window hide
    pause 1.5
    scene black

    show text Text(
        "Sábado por la mañana",
        size=80,
        color="#ffffff",
        outlines=[(4, "#000000", 0, 0)]
    ) at chapter_title
    window hide
    pause 3.0

    scene bedroom_day with fade

    play sound "audio/alarm.mp3"

    "El despertador empieza a sonar."

    "[player_name] tiene una cita importante esta mañana."

    stop sound

    menu:
        "Levantarse":
            jump wake_up_now

        "Dormir un rato más":
            jump sleep_more


# =========================================
# CHOICE - WAKE UP
# =========================================

label wake_up_now:

    scene pianoroom with fade

    "Se prepara rápidamente para no llegar tarde a la clase de piano"
    
    show ana_out2_normal at character_center with dissolve

    teacher "[player_name], puntual como siempre."

    teacher "Por favor, siéntate al piano. Serás la/él primera en tocar"

    a "Está bien."

    "Solo quedaban dos semanas para que terminaran las clases de piano."

    "Quería demostrar lo mucho que había mejorado con el instrumento que tanto le gustaba."

    "..."

    teacher "¡Muy bien!"

    teacher "Ya puedes irte."

    teacher "Nos vemos la semana que viene."

    "Tras todas las actuaciones, [player_name] va a un pequeño restaurante con sus compañeros de clase."

    jump cat_scene

label sleep_more:

    scene pianoroom with fade

    show ana_out2_sad at character_center with dissolve

    teacher "[player_name], por desgracia tendrás que esperar a que tu compañera termine su actuación."

    "Como llegó tarde, se le han restado algunos puntos de la nota."

    "..."

    teacher "Muy bien, ya se pueden ir todos."

    "La mayoría de los alumnos salen del aula."

    teacher "[player_name], ¿podrías quedarte un momento?"

    hide ana_out2_sad with dissolve
    show ana_out2_normal at character_center with dissolve

    a "Por supuesto."

    teacher "¿Por qué has llegado tarde hoy? Nunca llegas tarde."

    a "Lo siento de nuevo... Estaba muy cansada."

    teacher "Lo entiendo."

    teacher "Solo asegúrate de que no vuelva a pasar."

    a "Lo haré"

    teacher "Nos vemos la semana que viene."

    "Tras las actuaciones, [player_name] va a un pequeño restaurante con sus compañeros de clase."

    jump cat_scene


# =========================================
# CAT SCENE
# =========================================

label cat_scene:

    scene house_day with fade

    show cat at character_center with dissolve

    "Cuando [player_name] llega a casa, se encuentra al gato de Stacy sentado junto a la ventana."

    hide cat with dissolve
    show cat at character_left with dissolve
    show ana_out2_normal at character_center with dissolve

    a "Hola, Milo."

    play sound "audio/cat.mp3"

    a "Si... Ya debería poner en orden mi habitación de una vez."

    a "Llevo más de una semana intentando limpiarla."

    hide cat with dissolve

    play sound "audio/phone.mp3"

    "De repente, su teléfono empieza a sonar."

    hide ana_out2_normal at character_center with dissolve
    show ana_out2_happy at character_center with dissolve

    "[player_name] mira la pantalla y sonríe."

    "Era su madre."

    a "¡Hola, mamá!"

    mom "Hola, cariño. ¿Lo tienes todo listo para tu viaje del próximo fin de semana?"

    a "Sí, ese es el plan."

    mom "Bien."

    mom "¿Y qué tal te va por allí?"

    a "Últimamente he estado bastante ocupada"

    a "El trabajo me ha tenido muy ocupada y me he centrado en terminar mi curso."

    mom "Me alegro de que te esfuerces tanto."

    mom "Pero no te olvides de cuidarte también."

    a "No te preocupes, mamá. Estoy bien."

    mom "Eso es lo que dice toda hija."

    a "Y toda madre se preocupa demasiado."

    mom "Quizás."

    "Las dos siguen charlando unos minutos más."

    window hide
    scene black with fade
    show text Text(
        "Lunes por la mañana",
        size=80,
        color="#ffffff",
        outlines=[(4, "#000000", 0, 0)]
    ) at chapter_title
    window hide
    pause 3.0

    scene house_day with fade

    show ana_work_normal at character_center with dissolve

    "A primera hora de la mañana, [player_name] empieza a prepararse para ir al trabajo."

    hide ana_work_normal
    show ana_work_happy at character_right with dissolve
    show friend_house_happy at character_left with dissolve

    s "¡Buenos días!"

    a "¡Buenos días! ¿Por qué estás tan emocionada?"

    s "¿Te has olvidado? ¡Hoy es mi segunda cita con Charles!"

    a "¡Es verdad! ¿Ya te estás preparando?"

    s "¡Por supuesto! Vamos a comer juntos en ese pequeño restaurante."

    s "Según Charles, la comida es muy buena."

    a "¿En serio? ¿Qué restaurante es?"

    s "Es ese localcito que hay cerca del centro de la ciudad."

    s "Charles dice que allí sirven una comida increíble."

    a "Ah, conozco ese sitio."

    a "He estado allí unas cuantas veces con gente de mi clase de piano."

    s "¿En serio? ¿Qué te pareció?"

    a "Me gustó mucho. La comida estaba buenísima y el ambiente era muy acogedor."

    s "¡Me alegro de oírlo!"

    s "¡Ah, se me olvidaba decírtelo!"

    s "¡Charles conoce a alguien que trabaja allí!"

    menu:
        "Ya veo... Pero ¿por qué me cuentas esto?":
            a "Ya veo... Pero ¿por qué me cuentas esto?" 

            s "Todavía no puedo contarte nada, pero alguien de allí le preguntó a Charles por ti..." 

            a "¿Quién?" 

            s "¡Mira qué hora es! ¡Tienes que irte a trabajar!" 

            a "Tienes razón..." 

            a "Es bastante raro, ¿no?" 

            s "Sí, lo es" 

            a "¡Adiós! Jajaja"

        "Genial":
            a "Pero, ¿por qué me cuentas esto?" 

            s "Todavía no puedo decirte nada, pero alguien de allí le preguntó a Charles por ti..."  

            a "¿Quién fue?" 

            s "Por ahora es un secreto." 

            a "Vamos, Stacy..." 

            s "No." 

            s "Ya te enterarás con el tiempo." 

            a "Ahora sí que tengo curiosidad." 

            s "Bien." 

            s "Pero mira qué hora es! Tienes que irte a trabajar." 

            a "Tienes razón." 

            a "¡Adiós!" 

            s "¡Buena suerte en el trabajo!"
    
    jump work_day

label work_day:

    play music music_cafe fadein 1.0
    scene cafe_day with fade
    show ana_work_normal at character_right with dissolve
    show james_work_surprised at character_left2 with dissolve

    j "¿Ya has llegado?"

    a "¡Buenos días, James!"

    hide james_work_surprised at character_left2 with dissolve
    show james_work_normal at character_left2 with dissolve

    a "Sí, llego a esta hora todos los días..."

    j "a veo. Supongo que nunca me había fijado en que llegabas tan temprano."

    a "Es verdad... Normalmente llegas más tarde."

    j "Sí, hoy he pensado en empezar más temprano."

    j "Quizá pronto tenga noticias que contarte."

    a "¿Sobre qué?"

    j "Quizá me asciendan."

    a "¿A qué te refieres?"

    hide james_work_normal at character_left2
    hide ana_work_normal at character_right
    show ana_work_normal at character_center with dissolve
    play sound "audio/phone.mp3"

    "De repente, su teléfono empieza a sonar."

    a "Hola, Mary?"

    m "[player_name]! ¿Cómo estás?"

    a "Hola, estoy bien."

    a "Y tú?"

    m "Estoy genial, pero podría estar mejor..."

    a "No te entiendo..."

    m "Voy a volver a la cafetería."

    a "Pero ¿eso no es algo bueno?"

    m "Más o menos."

    m "Quería seguir viajando, pero no puedo dejarlo todo atrás sin más."

    menu:

        "Bueno... ¿Cuándo vas a volver?":

            m "Probablemente dentro de una semana más o menos."

            m "Bueno, tengo que irme. Hasta luego."

            a "¡Adiós!"

        "¿Y dónde estás?":

            m "En un hotel maravilloso junto a la playa."

            a "Suena genial."

            a "¿Cuándo vas a volver?"

            m "Probablemente dentro de una semana más o menos."

            m "Bueno, tengo que irme. Hasta luego"

            a "¡Adiós!"

    hide ana_work_normal at character_center
    show ana_work_normal at character_right with dissolve
    show james_work_normal at character_left2 with dissolve
    j "¿Quién era esa?"

    a "Mary. Ha dicho que va a volver"

    j "¡Qué bien!"

    a "Sí, será estupendo tenerla de nuevo por aquí."

    j "Bueno, como te dije antes, espero poder hablar con ella sobre un ascenso."

    a "Es una buena idea. Eres muy bueno en tu trabajo."

    j "Tú también. De hecho, eres la mejor persona de aquí."

    a "¿Ya le has preguntado por el ascenso?"

    j "Sí, unas tres veces."

    a "Prefiero no seguir molestándola."

    j "Bueno, ya veré qué me dice."

    a "De acuerdo. ¡Buena suerte!"

    hide james_work_normal at character_left2
    hide ana_work_normal at character_right 
    show ana_work_happy at character_center with dissolve

    "Ana se acercó a la clienta que acababa de entrar en la cafetería."

    play sound "audio/bell.mp3"

    c "¡Hola! ¿Qué tal estás hoy?"

    a "Estoy bien. ¿Y usted, señora?"

    c "Estoy bien. Me gustaría un capuchino, como siempre."

    a "¡De acuerdo!"

    c "¿Podrías traerme también un trozo de tarta?"

    a "Por supuesto. ¿De fresa?"

    c "En realidad... de piña."

    a "¿Probas algo nuevo?"

    c "Si! Jajaja."

    a "Aquí tiene."

    c "Maravilloso."

    hide ana_work_happy at character_center 
    show ana_work_normal at character_center with dissolve

    "Ana se pasó todo el día trabajando."

    "Clientes nuevos, clientes habituales..."

    "El local parecía estar cada vez más concurrido."

    hide ana_work_normal at character_center 
    show ana_work_normal at character_right with dissolve
    show james_work_normal at character_left2 with dissolve

    j "Ana, ¿puedo hablar contigo?"

    a "Claro. ¿Qué pasa?"

    j "¿Te has dado cuenta de que cada vez vienen más clientes?"

    a "Es verdad."

    j "¿Tienes idea de por qué?"

    menu:

        "¿Podría ser el nuevo menú?":

            j "Quizás, pero no ha cambiado tanto."

            j "Creo que la razón podrías ser tú."

            a "¿Yo?"

            j "Sí. Llevo aquí poco tiempo, pero me doy cuenta de cómo te trata la gente."

            j "Les caes muy bien."

        "Sinceramente, no lo sé.":

            j "Creo que la razón podrías ser tú."

            a "¿Yo?"

            j "Sí. Llevo aquí poco tiempo, pero veo cómo te trata la gente."

            j "Les caes muy bien."

            "..."

    window hide
    scene black with fade
    show text Text(
        "Al día siguiente...",
        size=80,
        color="#ffffff",
        outlines=[(4, "#000000", 0, 0)]
    ) at chapter_title
    window hide
    pause 3.0

    scene house_day with fade
    play music music_house fadein 1.0
    show ana_house_normal at character_right with dissolve
    show friend_house_happy at character_left with dissolve

    s "¡Buenos días!"

    a "¡Buenos días!"

    a "¿Qué tal te fue la cita de ayer?"

    s "¡Genial! La comida estaba buenísima."

    a "Quería preguntarte más cosas, pero ayer estuve muy ocupado."

    s "Lo entiendo. Yo también tuve un día agotador."

    a "¿Cómo van las cosas en el estudio de fotografía?"

    s "Todo va bien. Va a llegar una nueva modelo del extranjero."

    s "Así que hemos estado organizándolo todo."

    a "¿Sabes quién más va a volver?"

    s "¿Quién?"

    hide friend_house_happy at character_left
    show friend_house_surprised at character_left with dissolve

    a "Mary."

    s "¿Cómo lo sabes?"

    a "Me llamó ayer y me dijo que iba a volver."

    hide friend_house_surprised at character_left
    show friend_house_normal at character_left with dissolve

    a "Pero no parecía muy contenta."

    s "Entonces, ¿por qué iba a volver?"

    a "Por lo que entendí, dijo que tiene que ocuparse de la cafetería."

    s "Es comprensible. Lleva fuera casi desde que empezaste a trabajar allí."

    a "Tienes razón."

    s "¿Y qué hay de James? Por lo que me has contado, parece un buen chico."

    menu:

        "Es muy dedicado.":

            s "¿Sabes qué es lo raro? No parece que Mary conceda ascensos muy a menudo."

            a "Justo estaba pensando en eso."

            a "Parece que él realmente quiere uno."

            s "Igual que tú antes, ¿verdad?"

            a "Sí, pero ya sabes cómo es Mary."

            s "Bueno, espero de verdad que algún día puedas abrir tu propia cafetería."

            hide friend_house_normal
            show friend_house_happy at character_left with dissolve
            hide ana_house_normal
            show ana_house_normal at character_right with dissolve

            a "Gracias, Stacy. Siempre me apoyas."

            s "Claro. Eres mi mejor amiga."

        "Quiere un ascenso.":

            s "Igual que tú solías hacer, ¿verdad?"

            a "Sí, pero ya sabes cómo es Mary."

            s "La verdad es que no me cae muy bien."

            s "Sé que algún día tendrás tu propia cafetería, y será increíble."

            s "No te preocupes demasiado si ella no se da cuenta de lo increíble que eres."

            hide friend_house_normal
            show friend_house_happy at character_left with dissolve
            hide ana_house_normal
            show ana_house_normal at character_right with dissolve

            a "¡Muchísimas gracias! Eres mi mejor amiga."

            s "¡Y tú también lo eres para mí!"

    window hide
    scene black with fade
    show text Text(
        "Sábado",
        size=80,
        color="#ffffff",
        outlines=[(4, "#000000", 0, 0)]
    ) at chapter_title
    window hide
    pause 3.0

    scene house_day
    show ana_out2_normal at character_center with dissolve

    "Hoy es la última clase de piano de [player_name]."

    "Va a dar una última actuación."

    a "Creo que lo tengo todo en la bolsa."

    a "Hoy quiero llegar lo antes posible."

    scene pianoroom
    show ana_out2_happy at character_center with dissolve

    a "¡Hola, profesora!"

    a "¡Hola, profesora!"

    teacher "¿Cómo estás, [player_name]?"

    a "Estoy bien. ¿Y tú?"

    teacher "Yo también estoy bien."

    hide ana_out2_happy
    show ana_out2_normal at character_center with dissolve

    teacher "Estoy terminando los preparativos para nuestra última clase."

    menu:
        "No pasa nada. Esperaré.":

            teacher "¿Sabes una cosa?"

            teacher "Pronto empezará aquí un nuevo curso."

            teacher "Seguro que te gustará."

            a "Suena interesante. ¿De qué trata?"

            teacher "Emprendimiento para pequeñas empresas."

            a "Suena muy interesante."

            teacher "Sabía que te gustaría."

            a "¿Quién lo impartirá??"

            teacher "Aún no lo sé..."

            teacher "Pero en cuanto lo sepa, te lo diré."

            a "De acuerdo. Muchas gracias."


        "Necesitas ayuda?":

            teacher "Me las arreglo sola, pero gracias."

            a "De nada."

            teacher "¿Sabes una cosa?"

            teacher "Pronto empezará aquí un nuevo curso."

            teacher "Seguro que te gustará."

            a "Suena interesante. ¿De qué trata?"

            teacher "Emprendimiento para pequeñas empresas."

            a "TSuena muy interesante."

            teacher "Bueno, será mejor que termine de prepararlo todo."

            a "¡De acuerdo!"

    "..."

    "La gente empezó a llegar poco a poco a la última clase de piano."

    teacher "¡Buenos días a todos!"

    teacher "Por fin hemos llegado a nuestra última clase de piano."

    teacher "Me gustaría darles las gracias a todos por su dedicación y esfuerzo."

    teacher "He metido los nombres de todos en un sorteo y los llamaré uno por uno."

    "Tras varias interpretaciones, se llamó a [player_name]."

    default new_song = False

    menu:

        "Tocar una pieza nueva que nunca haya probado antes.":
            $ new_song = True

            teacher "Diría que ha sido... diferente."

            teacher "Pero aun así..."

            teacher "Muy bien hecho."

            teacher "Hoy te has arriesgado."

            teacher "Eso requiere valor."

        "Tocar la pieza que he ensayado toda la semana.":

            teacher "Excelente interpretación, [player_name]."

            teacher "Tu dedicación se ha notado mucho en tu interpretación."

    teacher "Por cierto, [player_name]..."

    teacher "Creo que deberías plantearte seriamente ese curso de emprendimiento."

    a "Sin duda lo pensaré."

    jump chef

label chef:
    student "Chicos, ¿qué les parece si vamos a ese restaurante?"

    "Todos estuvieron de acuerdo y, tras despedirse de su profesor, se dirigieron allí juntos."

    scene restaurant_day
    play music music_piano fadein 1.0

    waiter "Hola a todos. ¿Cómo están?"

    waiter "Voy a tomar sus pedidos."

    waiter "Pero antes..."

    waiter "Son todos del centro de formación de aquí al lado?"

    "Todos asintieron con la cabeza."

    waiter "En ese caso..."

    waiter "Hoy los atenderá otra persona."

    "Todos se quedaron sorprendidos."

    show ana_out2_happy at character_left with dissolve
    show chef_work_normal at character_right with dissolve

    "[player_name] era la única que no se había dado cuenta, ya que estaba ocupada mirando una notificación en su celular."

    chef "Hola a todos."

    "Cuando [player_name] finalmente levantó la vista, vio a un hombre al que nunca había visto antes."

    window hide
    show cg2 with dissolve
    $ cg_2_unlocked = True
    pause
    hide cg2 with dissolve
    window show

    chef "Hoy seré yo quien tome nota de sus pedidos."

    hide ana_out2_happy at character_left
    show ana_out2_normal at character_left with dissolve

    chef "Y, por supuesto, si quieres, puedo recomendarte algo del menú."

    "Todos notaron que no dejaba de mirar de reojo a [player_name]."

    a "Me encantaría que me recomendara algo. Me gusta probar cosas nuevas."

    chef "Excelente."

    chef "¿Y cómo te llamas?"

    a "[player_name]."

    chef "Es un nombre precioso."

    chef "Me llamo Sebastián."

    "Después de tomar los pedidos de todos, se fue."

    hide chef_work_normal at character_right
    show chef_work_normal at character_right with dissolve

    "Una vez que todos terminaron de comer, Sebastián regresó."

    a "Chicos, hoy necesito irme a casa un poco más temprano."

    a "Fue genial tomar clases con todos ustedes."

    chef "¡Espera, [player_name]!"

    chef "¿Te gustó mi recomendación?"

    a "Sí, estuvo delicioso."

    a "Me gusta mucho este lugar."

    a "El ambiente es muy acogedor."

    chef "Yo también lo creo."

    chef "Espero volver a verte."

    menu:

        "Pienso volver.":

            a "Pienso volver."

            chef "¡Qué bien!."

            chef "¡Hasta la próxima!"

        "Bueno... adiós.":

            a "Bueno... adiós."

            chef "Adiós."

    play music music_house fadein 1.0
    scene house_day
    hide chef_work_normal at character_right
    show ana_out2_normal at character_center with dissolve
    play sound "audio/phone.mp3"

    "Al llegar a casa, [player_name] recibe una llamada telefónica."

    a "¿Mamá?"

    mom "Hola, cariño."

    mom "¿Cómo te fue en tu última clase?"

    menu:

        "Me fue muy bien.":

            a "Me fue muy bien."

            a "Me fue genial durante mi presentación."

            mom "¿Qué pieza tocaste?"

            if new_song:

                a "Adivina cuál toqué."

                mom "¿Una pieza nueva?"

                a "Si! jajaja."

                a "Me conoces tan bien."

                mom "Por supuesto."

                mom "Siempre te ha encantado probar cosas nuevas"

                a "Es verdad."

            else:

                a "Toqué la pieza que había estado practicando toda la semana."

                mom "Estoy segura de que sonó maravilloso."

                a "A la profesora pareció gustarle mucho."

        "Ya lo extraño.":

            a "Ya lo extraño."

            mom "Estoy segura de que pronto habrá otros cursos increíbles."

            a "De hecho, mi maestra lo mencionó."

            a "Pronto comenzará un nuevo curso."


    a "Tengo que darme prisa y terminar de empacar."

    a "Quiero llegar temprano."

    mom "Está bien."

    mom "Ya preparé todos tus platillos favoritos."

    a "Entonces sí que tengo que darme prisa."

    mom "Jajaja."

    "Poco después de que [player_name] terminara de organizar sus cosas, llegó Stacy."

    hide ana_out2_normal at character_right
    show friend_out_normal at character_left with dissolve
    show ana_out2_normal at character_right with dissolve

    s "Y?"

    a "Y qué?"

    s "Conociste a alguien nuevo hoy?"

    a "Si..."

    a "El chef del restaurante."

    s "¡Genial!"

    a "¿A qué te refieres?"

    s "¿Recuerdas cuando te dije que alguien quería conocerte?"

    a "Lo recuerdo..."

    a "¿Era él?"

    s "¡Sí!"

    s "Charles lo conoce desde hace mucho tiempo."

    a "¿Entonces Charles le habló de mí?"

    s "Exacto."

    s "Sebastián ya te había visto antes."

    s "Pero siempre estaba demasiado ocupado para venir a hablar contigo."

    s "Al final se lo comentó a Charles."

    s "Y Charles se dio cuenta de inmediato de que se refería a ti."

    a "Wow..."

    a "Tengo que irme."

    a "¿Podemos hablar más sobre esto más tarde?"

    s "Por supuesto."

    "[player_name] Se fue rápidamente a la casa de su mamá."

    window hide 
    jump end


label end:
    window hide 
    scene black with fade

    centered "{color=#FFFFFF}{size=+20}¡Gracias por jugar la Demo!{/size}{/color}"

    centered "{color=#FFFFFF}{i}Continuará...{/i}{/color}"

    return