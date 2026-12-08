# Do older payment-terminal card readers cope with ML-DSA signature sizes?

I've wondered whether smart-card readers in older payment terminals have buffer limits that would break with ML-DSA signatures, which are much larger than ECDSA ones. I haven't tested anything and don't have a source. Might be worth looking into for the embedded section.
