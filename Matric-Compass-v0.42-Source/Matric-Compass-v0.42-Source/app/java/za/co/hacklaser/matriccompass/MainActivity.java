package za.co.hacklaser.matriccompass;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import java.net.URI;
import java.util.Arrays;
import java.util.HashSet;
import java.util.Set;
import android.os.Bundle;
import android.webkit.*;
import android.widget.Toast;

public class MainActivity extends Activity {
    private WebView web;
    private static final String HOME = "https://matric-compass.invalid/index.html";
    private static final String SYNC = "https://matric-compass.invalid/updates.json";
    private static final String FEED = "https://matric-compass.hacklaser-matric-compass.workers.dev/updates.json?client=41";
    private static final Set<String> TRUSTED_HOSTS = new HashSet<>(Arrays.asList("samac.org.za","www.mandelarhodes.org","bursary.sasria.co.za","bvm.gov.za","careers.clicksgroup.co.za","cib.nedbank.co.za","exxaro-learnership.erecruit.co","group.nedbank.co.za","jobs.hensoldt.net","misbursaries.westerncape.gov.za","nstf.org.za","randrefinery.mcidirecthire.com","sanzaf.org.za","studies.nwu.ac.za","studytrust.org.za","uct.ac.za","vhembe.gov.za","waawfoundation.org","www.cput.ac.za","www.dsac.gov.za","www.education.gov.za","www.eservices.gov.za","www.harmony.co.za","www.liberty.co.za","www.pamun.gov.za","www.polokwane.gov.za","www.sants.co.za","www.student.uct.ac.za","www.ufs.ac.za","www.westerncape.gov.za","www.wits.ac.za","ienabler.pec.edu.za","mopanicollege.edu.za","sedcol.co.za","www.ehlanzenicollege.co.za","www.pecollege.edu.za","www.sedcol.co.za","apply.ufs.ac.za","blog.nwu.ac.za","cms.cut.ac.za","files.su.ac.za","ienabler.ufh.ac.za","mobi.unisa.ac.za","reg.unizulu.ac.za","ross.ru.ac.za","studyatukzn.ukzn.ac.za","undergrad.uct.ac.za","vut.ac.za","webapps.uj.ac.za","www.cput.ac.za","www.dut.ac.za","www.mandela.ac.za","www.mut.ac.za","www.smu.ac.za","www.spu.ac.za","www.su.ac.za","www.tut.ac.za","www.ul.ac.za","www.ump.ac.za","www.univen.ac.za","www.uwc.ac.za","www.wits.ac.za","www.wsu.ac.za","www1.up.ac.za","inforegulator.org.za","bccollege.co.za","www.mysedcol.co.za","emcol.co.za","gscollege.edu.za","ienabler.gscollege.edu.za","vhembe.gov.za","group.nedbank.co.za","applications.ukzn.ac.za","degree.uct.ac.za","drupalwebprod-files.up.ac.za","files.su.ac.za","studies.nwu.ac.za","vut.ac.za","wsu.ac.za","www.cao.ac.za","www.cput.ac.za","www.mandela.ac.za","www.ru.ac.za","www.tut.ac.za","www.ufh.ac.za","www.ufs.ac.za","www.uj.ac.za","www.ul.ac.za","www.univen.ac.za","www.uwc.ac.za","applications-prod.tut.ac.za","applications-prod.vut.ac.za","applications.ukzn.ac.za","applications.wsu.ac.za","apply.ufs.ac.za","applyonline.uct.ac.za","apps.mandela.ac.za","bolandcollege.com","bursary.sasria.co.za","bvm.gov.za","caocheck.ukzn.ac.za","cib.nedbank.co.za","cjc.edu.za","degree.uct.ac.za","dev.ufh.ac.za","drupalwebprod-files.up.ac.za","exxaro-learnership.erecruit.co","falsebaycollege.co.za","files.su.ac.za","ienabler.spu.ac.za","ienabler.tut.ac.za","ienabler.ufh.ac.za","ienabler.ump.ac.za","ksdcollege.edu.za","lgseta.org.za","lifestudent.smu.ac.za","my.nsfas.org.za","myadmin.unisa.ac.za","myapplication.ufs.ac.za","nrfconnect.nrf.ac.za","onlineapplication.smu.ac.za","prospectus.cput.ac.za","registration.uj.ac.za","ross.ru.ac.za","saa.ukzn.ac.za","sccollege.co.za","self-service.wits.ac.za","status.wsu.ac.za","statuscheck.vut.ac.za","student.sun.ac.za","student.uj.ac.za","student.uwc.ac.za","studentsonline.uct.ac.za","studies.nwu.ac.za","studyatukzn.ukzn.ac.za","taletsotvetcollege.app","tnc.edu.za","ulc-prod-webserver.ul.ac.za","undergrad.uct.ac.za","unisa.ac.za","urkey.cut.ac.za","usaf.ac.za","vssweb.nwu.ac.za","vut.ac.za","wsu.ac.za","www.bccollege.co.za","www.cao.ac.za","www.capricorncollege.edu.za","www.cct.edu.za","www.coastalkzn.co.za","www.cput.ac.za","www.cut.ac.za","www.dhet.gov.za","www.diploma.uct.ac.za","www.dsac.gov.za","www.dut.ac.za","www.education.gov.za","www.eec.edu.za","www.efet.co.za","www.ehlanzenicollege.co.za","www.emcol.co.za","www.esayidifet.co.za","www.eservices.gov.za","www.ewc.edu.za","www.flaviusmareka.net","www.funzalushaka.doe.gov.za","www.goldfieldsfet.edu.za","www.gscollege.co.za","www.harmony.co.za","www.ikhalacollege.co.za","www.ingwecollege.co.za","www.khc.edu.za","www.lephalalefetcollege.co.za","www.letabafet.co.za","www.liberty.co.za","www.lovedale.edu.za","www.lovedalecollege.co.za","www.majuba.edu.za","www.malutifet.org.za","www.mandela.ac.za","www.mnambithicollege.co.za","www.mopanicollege.edu.za","www.motheofet.co.za","www.mthashanafet.co.za","www.mut.ac.za","www.ncrfet.edu.za","www.ncufetcollege.edu.za","www.nkangalafet.edu.za","www.northlink.co.za","www.nsfas.org.za","www.orbitcollege.co.za","www.pecollege.edu.za","www.ru.ac.za","www.sarao.ac.za","www.sedcol.co.za","www.sekfetcol.co.za","www.smu.ac.za","www.spu.ac.za","www.su.ac.za","www.swgc.co.za","www.taletso.edu.za","www.thekwinicollege.co.za","www.tnc.edu.za","www.tsc.edu.za","www.tut.ac.za","www.uct.ac.za","www.ufetc.edu.za","www.ufh.ac.za","www.ufs.ac.za","www.uj.ac.za","www.ul.ac.za","www.umfolozicollege.co.za","www.ump.ac.za","www.unisa.ac.za","www.univen.ac.za","www.unizulu.ac.za","www.up.ac.za","www.uwc.ac.za","www.vhembefet.co.za","www.vuselelacollege.co.za","www.waterbergcollege.co.za","www.westcoastcollege.co.za","www.westcol.co.za","www.westerncape.gov.za","www.wits.ac.za","www.wsu.ac.za","www1.up.ac.za"));
    @Override public void onCreate(Bundle saved) {
        super.onCreate(saved);
        WebView.setWebContentsDebuggingEnabled(false);
        web = new WebView(this);
        setContentView(web);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setAllowFileAccess(false);
        web.getSettings().setAllowContentAccess(false);
        web.getSettings().setAllowFileAccessFromFileURLs(false);
        web.getSettings().setAllowUniversalAccessFromFileURLs(false);
        web.getSettings().setJavaScriptCanOpenWindowsAutomatically(false);
        CookieManager.getInstance().setAcceptCookie(false);
        web.getSettings().setBlockNetworkLoads(true);
        web.getSettings().setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        web.getSettings().setSupportMultipleWindows(false);
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
                if(SYNC.equals(req.getUrl().toString()) && "GET".equals(req.getMethod())) return readCatalogue();
                if(req.getUrl().toString().startsWith("https://matric-compass.invalid/guide/")) return guideAsset(req);
                if(HOME.equals(req.getUrl().toString())) {
                    try { return new WebResourceResponse("text/html", "UTF-8", getAssets().open("index.html")); }
                    catch (java.io.IOException e) { return null; }
                }
                return new WebResourceResponse("text/plain","UTF-8",new java.io.ByteArrayInputStream(new byte[0]));
            }
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
                return handleLink(req.getUrl().toString(), req.isForMainFrame());
            }
            @Override public boolean shouldOverrideUrlLoading(WebView view, String url) {
                return handleLink(url, true);
            }
        });
        web.loadUrl(HOME);
    }

    private static final Set<String> GUIDE_IDS = new HashSet<>(Arrays.asList("direct","tvet","documents","status","funding","cao","offer","security"));
    private WebResourceResponse guideError(int code, String reason) {
        return new WebResourceResponse("text/plain", "UTF-8", code, reason,
            java.util.Collections.emptyMap(), new java.io.ByteArrayInputStream(new byte[0]));
    }
    private WebResourceResponse guideAsset(WebResourceRequest req) {
        if(!"GET".equals(req.getMethod()) && !"HEAD".equals(req.getMethod())) return guideError(405,"Method Not Allowed");
        if(req.isForMainFrame() || req.getUrl().getQuery()!=null) return guideError(404,"Not Found");
        String path=req.getUrl().getEncodedPath();
        if(path==null || !path.matches("/guide/[a-z]+\\.(mp4|webp)")) return guideError(404,"Not Found");
        String id=path.substring("/guide/".length(),path.lastIndexOf('.'));
        if(!GUIDE_IDS.contains(id)) return guideError(404,"Not Found");
        try (java.io.InputStream in=getAssets().open(path.substring(1));
             java.io.ByteArrayOutputStream out=new java.io.ByteArrayOutputStream()) {
            byte[] buf=new byte[32768]; int got;
            while ((got=in.read(buf))!=-1) {
                if(out.size()+got>2*1024*1024)return guideError(404,"Not Found");
                out.write(buf,0,got);
            }
            byte[] bytes=out.toByteArray(); int start=0, end=bytes.length-1;
            String range=null;
            for(java.util.Map.Entry<String,String> e:req.getRequestHeaders().entrySet())
                if("Range".equalsIgnoreCase(e.getKey()))range=e.getValue();
            if(range!=null) {
                java.util.regex.Matcher m=java.util.regex.Pattern.compile("^bytes=(\\d{0,9})-(\\d{0,9})$").matcher(range);
                if(!m.matches() || (m.group(1).isEmpty()&&m.group(2).isEmpty()))return guideError(416,"Range Not Satisfiable");
                if(m.group(1).isEmpty())start=Math.max(0,bytes.length-Integer.parseInt(m.group(2)));
                else {
                    start=Integer.parseInt(m.group(1));
                    if(!m.group(2).isEmpty())end=Math.min(end,Integer.parseInt(m.group(2)));
                }
                if(start>end || start>=bytes.length) return guideError(416,"Range Not Satisfiable");
            }
            java.util.Map<String,String> headers=new java.util.HashMap<>();
            headers.put("Accept-Ranges","bytes");
            headers.put("Content-Length",String.valueOf(end-start+1));
            headers.put("Cache-Control","max-age=86400");
            headers.put("X-Content-Type-Options","nosniff");
            if(range!=null)headers.put("Content-Range","bytes "+start+"-"+end+"/"+bytes.length);
            return new WebResourceResponse(path.endsWith(".mp4")?"video/mp4":"image/webp",null,
                range==null?200:206,range==null?"OK":"Partial Content",headers,
                "HEAD".equals(req.getMethod())?new java.io.ByteArrayInputStream(new byte[0]):new java.io.ByteArrayInputStream(bytes,start,end-start+1));
        } catch(java.io.IOException | RuntimeException ignored) {
            return guideError(404,"Not Found");
        }
    }

    private WebResourceResponse readCatalogue() {
        javax.net.ssl.HttpsURLConnection c = null;
        try {
            c = (javax.net.ssl.HttpsURLConnection) new java.net.URL(FEED).openConnection();
            c.setInstanceFollowRedirects(false);
            c.setConnectTimeout(3500);
            c.setReadTimeout(5500);
            c.setUseCaches(false);
            c.setRequestProperty("Accept", "application/json");
            if (c.getResponseCode() != 200 || c.getContentType() == null ||
                !c.getContentType().startsWith("application/json")) throw new java.io.IOException("Catalogue unavailable");
            try (java.io.InputStream in = c.getInputStream();
                 java.io.ByteArrayOutputStream out = new java.io.ByteArrayOutputStream()) {
                final byte[] buf = new byte[4096];
                int n;
                while ((n = in.read(buf)) != -1) {
                    if (out.size() + n > 450000) throw new java.io.IOException("Catalogue exceeds size limit");
                    out.write(buf, 0, n);
                }
                return new WebResourceResponse("application/json", "UTF-8", 200, "OK",
                    java.util.Collections.singletonMap("Cache-Control", "no-store"),new java.io.ByteArrayInputStream(out.toByteArray()));
            }
        } catch (java.io.IOException ignored) {
            return new WebResourceResponse("application/json", "UTF-8", 503, "Offline",
                java.util.Collections.singletonMap("Cache-Control", "no-store"),new java.io.ByteArrayInputStream(new byte[0]));
        } finally {
            if (c != null) c.disconnect();
        }
    }

    @Override protected void onResume() {
        super.onResume();
        if(web!=null) web.evaluateJavascript("if(typeof window.refreshMatricCompassCatalogue==='function') window.refreshMatricCompassCatalogue()", null);
    }
    @Override public void onBackPressed() {
        web.evaluateJavascript("typeof goBack === 'function' && goBack()", result -> {
            if (!"true".equals(result)) finish();
        });
    }

    private static final int SAVE_CALENDAR=706;
    private String pendingCalendar;
    private void saveCalendarDocument(String value) {
        if(value.length()>14000 || pendingCalendar!=null)return;
        Uri local=Uri.parse(value);
        if(!"https".equals(local.getScheme())||!"matric-compass.invalid".equals(local.getAuthority())||
            !"/save-calendar".equals(local.getEncodedPath()) || local.getFragment()!=null ||
            local.getEncodedQuery()==null || !local.getEncodedQuery().startsWith("ics=") ||
            local.getQueryParameterNames().size()!=1 || local.getQueryParameters("ics").size()!=1)return;
        String contents=local.getQueryParameter("ics");
        if(contents==null || contents.length()>9000 ||
            !contents.startsWith("BEGIN:VCALENDAR\r\n") ||
            !contents.endsWith("END:VCALENDAR\r\n") ||
            !contents.contains("\r\nBEGIN:VEVENT\r\n") ||
            !contents.contains("\r\nBEGIN:VALARM\r\nTRIGGER:-P1D\r\n"))return;
        Intent create=new Intent(Intent.ACTION_CREATE_DOCUMENT);
        create.addCategory(Intent.CATEGORY_OPENABLE);
        create.setType("text/calendar");
        create.putExtra(Intent.EXTRA_TITLE,"matric-compass-reminder.ics");
        pendingCalendar=contents;
        try { startActivityForResult(create,SAVE_CALENDAR); }
        catch (ActivityNotFoundException e) {
            pendingCalendar=null;
            Toast.makeText(this,"No app available to save the calendar file",Toast.LENGTH_SHORT).show();
        }
    }
    @Override protected void onActivityResult(int requestCode,int resultCode,Intent result) {
        super.onActivityResult(requestCode,resultCode,result);
        if(requestCode!=SAVE_CALENDAR)return;
        String contents=pendingCalendar; pendingCalendar=null;
        if(resultCode!=RESULT_OK || contents==null || result==null || result.getData()==null ||
            !"content".equals(result.getData().getScheme()))return;
        try(java.io.OutputStream out=getContentResolver().openOutputStream(result.getData(),"w")){
            if(out==null)throw new java.io.IOException("Save unavailable");
            out.write(contents.getBytes(java.nio.charset.StandardCharsets.UTF_8));
            Toast.makeText(this,"Calendar file saved. Import it in your calendar app.",Toast.LENGTH_LONG).show();
        } catch(java.io.IOException | SecurityException e) {
            Toast.makeText(this,"Could not save the calendar file",Toast.LENGTH_SHORT).show();
        }
    }

    private boolean handleLink(String value, boolean mainFrame) {
        if (HOME.equals(value)) return false;
        if (!mainFrame) return true;
        // Fixed public support address. Open a user-controlled draft only.
        if ("mailto:businesstwo0901@gmail.com?subject=Matric%20Compass%20problem%20report".equals(value)) {
            try {
                startActivity(new Intent(Intent.ACTION_SENDTO, Uri.parse(value)));
            } catch (ActivityNotFoundException ignored) {
                Toast.makeText(this, "No email app installed. Copy the address from Settings.", Toast.LENGTH_LONG).show();
            }
            return true;
        }

        if ("https://matric-compass.invalid/checklist-print".equals(value) && HOME.equals(web.getUrl())) {
            android.print.PrintManager manager =
                (android.print.PrintManager) getSystemService(android.content.Context.PRINT_SERVICE);
            if (manager != null) {
                try {
                    manager.print("Matric Compass application checklist",
                        web.createPrintDocumentAdapter("Matric Compass application checklist"),
                        new android.print.PrintAttributes.Builder().build());
                } catch (RuntimeException ignored) {
                    Toast.makeText(this, "Couldn’t open printing. Try Copy checklist instead.", Toast.LENGTH_LONG).show();
                }
            } else {
                Toast.makeText(this, "Printing unavailable. Try Copy checklist instead.", Toast.LENGTH_LONG).show();
            }
            return true;
        }

        if(value.startsWith("https://matric-compass.invalid/save-calendar?ics=")) {
            saveCalendarDocument(value);
            return true;
        }
        try {
            URI u = new URI(value);
            String host = u.getHost();
            if (!"https".equals(u.getScheme()) || host == null || u.getRawUserInfo() != null
                    || (u.getPort() != -1 && u.getPort() != 443)
                    || !TRUSTED_HOSTS.contains(host.toLowerCase(java.util.Locale.ROOT))) return true;
            Intent open = new Intent(Intent.ACTION_VIEW, Uri.parse(u.toASCIIString()));
            open.addCategory(Intent.CATEGORY_BROWSABLE);
            startActivity(open);
        } catch (java.net.URISyntaxException ignored) {
            // Ignore malformed links.
        } catch (ActivityNotFoundException e) {
            Toast.makeText(this, "No browser available", Toast.LENGTH_SHORT).show();
        }
        return true;
    }
}
