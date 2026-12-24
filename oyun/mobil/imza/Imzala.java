import com.android.apksig.*; import java.io.*; import java.security.*; import java.security.cert.X509Certificate; import java.util.*;
/** java -cp apksig.jar Imzala.java <anahtar.p12> <şifre dosyası> <giren.apk> <çıkan.apk> */
public class Imzala { public static void main(String[] a) throws Exception {
  char[] s = new String(java.nio.file.Files.readAllBytes(new File(a[1]).toPath())).trim().toCharArray(); KeyStore k = KeyStore.getInstance("PKCS12"); try (InputStream i = new FileInputStream(a[0])) { k.load(i, s); }
  PrivateKey p = (PrivateKey) k.getKey("bavi", s); X509Certificate c = (X509Certificate) k.getCertificate("bavi");
  new ApkSigner.Builder(List.of(new ApkSigner.SignerConfig.Builder("BAVI", p, List.of(c)).build())).setInputApk(new File(a[2])).setOutputApk(new File(a[3])).setMinSdkVersion(26).setV1SigningEnabled(false).setV2SigningEnabled(true).setV3SigningEnabled(true).build().sign();
  ApkVerifier.Result r = new ApkVerifier.Builder(new File(a[3])).build().verify(); System.out.println("imza geçerli: " + r.isVerified() + " v2 " + r.isVerifiedUsingV2Scheme() + " v3 " + r.isVerifiedUsingV3Scheme() + " " + r.getErrors() + r.getWarnings()); if (!r.isVerified()) System.exit(1);
  StringBuilder b = new StringBuilder(); for (byte x : MessageDigest.getInstance("SHA-256").digest(c.getEncoded())) b.append(String.format("%02X:", x)); System.out.println("SHA-256 " + b.substring(0, b.length() - 1));
} }
