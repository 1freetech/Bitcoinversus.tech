---
post_id: 19567
title: "OSC++.009: Member Functions"
date: "2026-09-30T11:16:38"
modified: "2026-09-30T20:09:06"
permalink: "https://bitcoinversus.tech/2026/09/30/cpp-lesson-9-member-functions/"
categories: [44329, 5812, 2509703, 6]
featured_media: 19569
status: "publish"
---

<p class="wp-block-paragraph">A <strong>member function</strong> is a function that belongs to a class. It lets an object perform an action using the data stored inside that object.</p>
<h2 class="wp-block-heading">Start With a Game Score</h2>
<p class="wp-block-paragraph">In Lesson 8, we used classes to group related data. Now we can give a class an action.</p>
<pre class="wp-block-code"><code>#include &lt;iostream&gt;

class Player {
public:
    int score;

    void showScore() {
        std::cout &lt;&lt; "Score: " &lt;&lt; score &lt;&lt; "\n";
    }
};

int main() {
    Player hero;
    hero.score = 100;
    hero.showScore();

    return 0;
}</code></pre>
<p class="wp-block-paragraph"><code>showScore()</code> is a member function because it is defined inside the <code>Player</code> class. The <code>hero</code> object calls it with <code>hero.showScore()</code>.</p>
<h2 class="wp-block-heading">Data and Actions Together</h2>
<ul class="wp-block-list"><li><code>score</code> is data stored by the object.</li><li><code>showScore()</code> is an action the object can perform.</li><li>The dot operator connects the object to its member: <code>hero.showScore()</code>.</li></ul>
<h2 class="wp-block-heading">Bitcoin Mining Example</h2>
<pre class="wp-block-code"><code>#include &lt;iostream&gt;

class Miner {
public:
    bool running;

    void showStatus() {
        if (running) {
            std::cout &lt;&lt; "Miner is on\n";
        } else {
            std::cout &lt;&lt; "Miner is off\n";
        }
    }
};</code></pre>
<p class="wp-block-paragraph">The new programming idea is still the same: <code>showStatus()</code> belongs to <code>Miner</code>, so a <code>Miner</code> object can use that function to report its simple on/off state.</p>
<h2 class="wp-block-heading">Sports Example</h2>
<pre class="wp-block-code"><code>class Team {
public:
    int points;

    void addPoint() {
        points = points + 1;
    }
};</code></pre>
<p class="wp-block-paragraph">If a <code>Team</code> object calls <code>addPoint()</code>, its own points increase by one. The action and the data it changes stay together in the same class.</p>
<h2 class="wp-block-heading">Video Reference</h2>
<p class="wp-block-paragraph">The freeCodeCamp C++ beginner course includes a dedicated Object Functions section that demonstrates functions attached to C++ objects. The embedded video begins near that part of the course.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/vLnPwxZdW4Y?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;start=12881&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>
<h2 class="wp-block-heading">Practice</h2>
<ol class="wp-block-list"><li>Create a class named <code>Game</code>.</li><li>Add an integer named <code>lives</code>.</li><li>Add a member function named <code>showLives()</code>.</li><li>Create one <code>Game</code> object and set <code>lives</code> to 3.</li><li>Call <code>showLives()</code> with the object.</li></ol>
<h2 class="wp-block-heading">Key Takeaway</h2>
<p class="wp-block-paragraph">A member function is an action that belongs to a class. An object uses the dot operator to call that action. This keeps related data and behavior together.</p>