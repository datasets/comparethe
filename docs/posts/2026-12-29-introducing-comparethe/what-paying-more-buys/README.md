---
title: "What does paying more actually buy you?"
description: "Product comparisons rarely show the one thing you want to know: what you get for spending more. Comparethe puts price against quality on one chart, with the figures and sources shown."
date: 2026-12-29
---

Say you need a new phone. You could spend $200 or $1,200. You know the expensive one is better. What you want to know is how much better, and where the extra money stops buying you much.

Try to find that out. You will get lists of ten phones, all of them "best" for something. You will get 3,000 words of specifications ending in "it depends on your needs". What you will rarely get is one picture with price along the bottom and quality up the side.

That picture is what we are building, one product category at a time. It is called [Comparethe](https://datahub.io/compare).

## One chart

Here is one we made this week. We wanted to know which dictation app to use, the kind that types what you say.

![Twelve dictation apps plotted by yearly price and by the share of dictations ready to send with no edit. Granola, at $0, scores 84.8%. Wispr Flow, at $144, scores 83.5%. Typeless, at $144, scores 86.3%.](dictation-frontier.png)

Wispr Flow is one of the best known, and it costs $144 a year. Granola costs nothing, and in a test Voice Arena published in December, in US English on a Mac, its text was ready to send about as often: 84.8% of the time against 83.5%. Wispr Flow left less to fix when it slipped, and Granola's dictation is still in beta. The hollow dot is Speechify, whose own pages disagree about whether it is free.

The line across the top is the **frontier**: the apps that nothing else beats for the same money or less. Economists call it the efficient, or Pareto, frontier. If a product is on the line, paying for it can make sense. If it is well below the line, something else scores higher for the same money or less. If it is just below, as Wispr Flow is, call it a tie and look at the price.

You can see at a glance which products are worth a closer look. Then you can ask a better question than "which is best?": is the next step up worth it to me?

## What a chart can't tell you

A score measures one thing. The dictation score says how often the text comes out right. It says nothing about privacy, and for some people that decides it: an app that keeps your voice on your own computer may be worth more corrections. So each new page also says who it is for, what we would choose, when we would choose something else, and what we did not check.

Some categories have no honest number for quality. Then there is no chart, and we do not invent one.

## How we make them

Comparethe is data-driven: we start from figures, not opinions. New comparisons follow the same rules:

- **Prices come from the makers' own pages,** with a link and the date we read them.
- **Scores come from a published test or a measurement,** and we say who ran it and what they sell.
- **AI agents do the reading, and a second agent checks it.** The page says so, and lists what could not be confirmed.
- **There are no affiliate links.**
- **Our text and price data are free to reuse,** and corrections are welcome [on GitHub](https://github.com/datasets/comparethe).

It is early. There are 23 comparisons so far, only a few have a frontier chart, and some older pages need work. The aim is a frontier for every category where quality can be measured.

Later we would like you to set your own weights. If battery life matters to you more than the camera, the line should move.

[Have a look](https://datahub.io/compare), and [tell us](https://github.com/datasets/comparethe/issues) what you are trying to choose.
