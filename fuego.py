js = f"""
async function funcion() {{
    console.log("Ésto es un console log normal desde fuego . js @ PRECARGA")        
    country_ip = localStorage.getItem('country_ip');
    country_geolocation = localStorage.getItem('country_geolocation');
    country_header = localStorage.getItem('country_header');
    traffic_source = localStorage.getItem('traffic_source');
    
    // Extrae el vid de window.gaGlobal
    ga_vid = '';
    if (window.gaGlobal && window.gaGlobal.vid) {{
        ga_vid = window.gaGlobal.vid;
    }}
    
    // Extrae los parámetros de Google Ads de localStorage
    ads_gclid = 'organico';
    ads_adgroupid = 'n/a';
    const adsParamsStr = localStorage.getItem('splashmix_ads_params');
    if (adsParamsStr) {{
        try {{
            const adsParams = JSON.parse(adsParamsStr);
            if (adsParams.gclid) {{
                ads_gclid = adsParams.gclid;
            }}
            if (adsParams.adgroupid) {{
                ads_adgroupid = adsParams.adgroupid;
            }}
        }} catch (e) {{
            console.log('Error parsing splashmix_ads_params:', e);
        }}
    }}
    
    // Token de sesión que firma Firebase: es lo único con lo que el servidor reconoce al usuario.
    // El uid de localStorage no sirve para eso, porque cualquiera lo puede cambiar.
    const espera = (ms) => new Promise((listo) => setTimeout(listo, ms));
    const pideToken = async () => {{
        await window.firebaseListo; // firehead.py ya lo cargó e inició.
        const user = await new Promise((listo) => {{
            const deja = firebase.auth().onAuthStateChanged((u) => {{ deja(); listo(u); }});
        }});
        return user ? user.getIdToken() : null;
    }};
    let id_token = null;
    try {{
        id_token = await Promise.race([pideToken(), espera(15000).then(() => null)]);
    }} catch (e) {{
        console.log('No se pudo obtener la sesión de Firebase:', e);
    }}

    console.log("¿Fuego obtuvo sesión de Firebase?: ", id_token !== null)
    console.log("Éste es el country_ip que obtuvo fuego: ", country_ip)
    console.log("Éste es el GA vid que obtuvo fuego: ", ga_vid)
    console.log("Éste es el ads_gclid que obtuvo fuego: ", ads_gclid)
    console.log("Éste es el ads_adgroupid que obtuvo fuego: ", ads_adgroupid)
    
    arreglo = {{gaClient: ga_vid, country_ip: country_ip, country_geolocation: country_geolocation, country_header: country_header, traffic_source: traffic_source, ads_gclid: ads_gclid, ads_adgroupid: ads_adgroupid}}
    console.log("El arreglo que se está enviando es:" )
    console.log(arreglo)   
    return {{...arreglo, id_token: id_token}} // Aparte, para que el token no salga en la consola.
    }}
"""