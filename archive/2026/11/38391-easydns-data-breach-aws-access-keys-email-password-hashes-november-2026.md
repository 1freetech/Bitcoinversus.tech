# easyDNS Breach Exposes Customer AWS Keys and Email Password Hashes

WordPress ID: 38391
Status: publish
Published: 2026-11-30T23:00:32
Canonical: https://bitcoinversus.tech/2026/11/30/easydns-data-breach-aws-access-keys-email-password-hashes-november-2026/
Featured media: 38390

<!-- wp:paragraph -->
<p>Canadian domain registrar easyDNS disclosed a security incident on November 27, 2026, after discovering unauthorized access to its AWS account the previous day. Its <a href="https://easydns.com/blog/2026/11/27/easydns-data-breach/">customer notice, updated November 30</a>, confirms exposure of customer contact information, some externally supplied AWS access keys and easyMail password hashes. The incident illustrates why cloud credentials must be protected across organizational boundaries, a concern also addressed in our <a href="https://bitcoinversus.tech/2026/11/30/nist-cisa-ir-8587-cloud-identity-token-signing-key-security-2026/">coverage of NIST and CISA cloud identity guidance</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The November 30 community discussion on Reddit drew attention to the credential exposure. The discussion is a discovery source rather than primary evidence:</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[embed]https://www.reddit.com/r/pwnhub/comments/1y9cnzk/easydns_breach_exposes_100000_customer_records/[/embed]
<!-- /wp:shortcode -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Third-party integrations extend credential risk</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>easyDNS temporarily suspended its easyRoute53 integration and issued a <a href="https://easydns.com/blog/2026/11/26/urgent-rotate-aws-keys-stored-in-easydns-cp-immediately/">November 26 warning</a> directing affected users to rotate AWS keys. Amazon Route 53 provides managed domain-name resolution. An integration using customer-supplied credentials can modify resources within the permissions assigned to those credentials. Disclosure therefore creates a risk beyond the service provider's own account; the impact on individual customers depends on their identity policies and activity records.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>AWS recommends short-lived credentials where practical, narrowly scoped permissions and removal of obsolete access keys in its <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html">IAM security guidance</a>. Short-lived credentials limit the period of exposure but do not replace monitoring or access controls. The following AWS Support presentation explains defensive handling of long-lived keys and predates the incident:</p>
<!-- /wp:paragraph -->

<!-- wp:shortcode -->
[embed]https://www.youtube.com/watch?v=bib9vy5okOE[/embed]
<!-- /wp:shortcode -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Password hashing is not equivalent to credential protection</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The provider acknowledged that its affected mailbox password hashes used SHA-256 without individual salts. A cryptographic hash represents an input as a fixed-length value. A unique salt makes identical passwords produce different stored representations, while a suitably expensive password-hashing algorithm increases the computational cost of evaluating guesses. Ordinary fast hash functions alone are not preferred for password storage. The November 30 notice reports a migration to salted SHA512-CRYPT with 50,000 rounds. The change does not undo prior disclosure. Our <a href="https://bitcoinversus.tech/2026/11/29/bitwarden-native-passkey-windows-11-macos-webauthn-prf-november-2026/">passkey coverage</a> explores a different approach to authentication.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Containment and customer recovery</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The provider reports that DNS and email operations continued and that its control-panel passwords and REST API keys were not exposed. Its estimate for restoring easyRoute53 was later on November 30; that estimate is not a confirmed restoration. <a href="https://www.bleepingcomputer.com/news/security/easydns-data-breach-exposes-customer-personal-info-aws-keys/amp/">BleepingComputer</a> reported further details from the company's CEO, including approximately 100,000 active users notified. The number notified should not be interpreted as a count of compromised AWS accounts.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Affected customers should follow the provider's password-reset instructions, replace exposed AWS credentials, verify identity permissions and examine account activity for unauthorized changes. Contact information exposure also increases phishing risk, so recovery messages should be verified through trusted channels. Recovery planning benefits from tested backups, as explained in our <a href="https://bitcoinversus.tech/2026/11/29/restic-0-20-0-backup-restore-security-index-memory-november-2026/">backup restoration report</a>. Administrators can also apply staged verification principles described in our <a href="https://bitcoinversus.tech/2026/11/30/oschefinfra-005-policyfiles-dependency-locking-revisions-staged-deployment/">infrastructure deployment lesson</a>. The company has promised a fuller incident analysis; independently verified remediation and the final scope remain important questions.</p>
<!-- /wp:paragraph -->
