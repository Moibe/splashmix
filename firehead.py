import fireconfig

head = """
<script>
    // Firebase se carga e inicia aquí, y quien lo use espera a firebaseListo. Gradio mete los scripts del head sin respetar
    // su orden, así que con internet lento fire.js corría antes de que Firebase llegara y nunca se iniciaba.
    window.firebaseListo = (async () => {
        """ + fireconfig.firebase_config + """
        const carga = (parte) => new Promise((listo, falla) => {
            const script = document.createElement('script');
            script.src = 'https://www.gstatic.com/firebasejs/10.7.0/firebase-' + parte + '-compat.js';
            script.onload = listo;
            script.onerror = () => falla(new Error('No se pudo cargar Firebase ' + parte));
            document.head.appendChild(script);
        });
        await carga('app');
        await carga('auth');
        firebase.initializeApp(firebaseConfig);
        carga('firestore').catch((e) => console.log(e));
    })();
    window.firebaseListo.catch((e) => console.log('Firebase no está disponible:', e));
</script>
    <script>
    console.log("Hola estoy en HEAD.js de firehead.py @ BLOCKS")  
    </script>

<!-- Google Tag Manager -->
<script>
(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-585LHZXF');
window.dataLayer.push = (function(originalPush) {
      return function() {
        for (var i = 0; i < arguments.length; i++) {
          var event = arguments[i];
          if (event.event === 'clientIDLoaded' && event.gaGlobal) {
            // Guarda el vid desde gaGlobal en una variable global
            window.gaGlobal = event.gaGlobal;
            console.log('GA Global guardado en la variable global:', window.gaGlobal);
          }
        }
        return originalPush.apply(this, arguments);
      };
    })(window.dataLayer.push);

    for (var i = 0; i < window.dataLayer.length; i++) {
      var event = window.dataLayer[i];
      if (event && event.event === 'clientIDLoaded' && event.gaGlobal) {        
        window.gaGlobal = event.gaGlobal;
        console.log('GA Global encontrado en dataLayer:', window.gaGlobal);
        break;
      }
    }
</script>
<!-- End Google Tag Manager --> 
<script>document.documentElement.setAttribute('translate', 'no');</script>   
console.log("Más texto desde firehead:", window.gaClientID) 
"""